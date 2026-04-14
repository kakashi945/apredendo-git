from __future__ import annotations

import math
import secrets
from datetime import datetime, timedelta

from fastapi import HTTPException
from sqlmodel import Session, and_, col, or_, select

from app.models import CheckIn, Match, PartnerMessage, Swipe, SwipeDirection, User, Venue, VenueQRToken


def haversine_meters(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6_371_000
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return r * c


def create_qr_token(session: Session, venue_id: int, expires_in_minutes: int) -> VenueQRToken:
    venue = session.get(Venue, venue_id)
    if not venue:
        raise HTTPException(status_code=404, detail="Local parceiro não encontrado")

    token = secrets.token_urlsafe(20)
    qr = VenueQRToken(
        venue_id=venue_id,
        token=token,
        expires_at=datetime.utcnow() + timedelta(minutes=expires_in_minutes),
    )
    session.add(qr)
    session.commit()
    session.refresh(qr)
    return qr


def perform_checkin(session: Session, user_id: int, qr_token: str, latitude: float, longitude: float) -> CheckIn:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    token = session.exec(select(VenueQRToken).where(VenueQRToken.token == qr_token)).first()
    if not token:
        raise HTTPException(status_code=400, detail="QR inválido")
    if token.expires_at < datetime.utcnow():
        raise HTTPException(status_code=400, detail="QR expirado")

    venue = session.get(Venue, token.venue_id)
    if not venue:
        raise HTTPException(status_code=404, detail="Local parceiro não encontrado")

    distance = haversine_meters(latitude, longitude, venue.latitude, venue.longitude)
    if distance > venue.radius_meters:
        raise HTTPException(status_code=400, detail="Usuário fora da área permitida do local")

    active_checkin = session.exec(
        select(CheckIn).where(
            and_(
                CheckIn.user_id == user_id,
                CheckIn.venue_id == venue.id,
                CheckIn.expires_at > datetime.utcnow(),
            )
        )
    ).first()
    if active_checkin:
        return active_checkin

    checkin = CheckIn(
        user_id=user_id,
        venue_id=venue.id,
        expires_at=datetime.utcnow() + timedelta(hours=4),
    )
    session.add(checkin)
    session.commit()
    session.refresh(checkin)
    return checkin


def discover_users_in_venue(session: Session, venue_id: int, user_id: int):
    has_checkin = session.exec(
        select(CheckIn).where(
            and_(CheckIn.user_id == user_id, CheckIn.venue_id == venue_id, CheckIn.expires_at > datetime.utcnow())
        )
    ).first()
    if not has_checkin:
        raise HTTPException(status_code=403, detail="Faça check-in ativo neste local para descobrir perfis")

    active_checkins = session.exec(
        select(CheckIn).where(and_(CheckIn.venue_id == venue_id, CheckIn.expires_at > datetime.utcnow()))
    ).all()
    user_ids = [c.user_id for c in active_checkins if c.user_id != user_id]
    if not user_ids:
        return []

    return session.exec(select(User).where(col(User.id).in_(user_ids))).all()


def create_swipe(session: Session, swipe: Swipe) -> Match | None:
    if swipe.user_id == swipe.target_user_id:
        raise HTTPException(status_code=400, detail="Não é possível dar swipe em si mesmo")

    active_pair = session.exec(
        select(CheckIn).where(
            and_(
                CheckIn.user_id == swipe.user_id,
                CheckIn.venue_id == swipe.venue_id,
                CheckIn.expires_at > datetime.utcnow(),
            )
        )
    ).first()
    active_target = session.exec(
        select(CheckIn).where(
            and_(
                CheckIn.user_id == swipe.target_user_id,
                CheckIn.venue_id == swipe.venue_id,
                CheckIn.expires_at > datetime.utcnow(),
            )
        )
    ).first()
    if not active_pair or not active_target:
        raise HTTPException(status_code=403, detail="Ambos usuários precisam de check-in ativo no mesmo local")

    session.add(swipe)
    session.commit()
    session.refresh(swipe)

    if swipe.direction != SwipeDirection.LIKE:
        return None

    reverse_like = session.exec(
        select(Swipe).where(
            and_(
                Swipe.user_id == swipe.target_user_id,
                Swipe.target_user_id == swipe.user_id,
                Swipe.venue_id == swipe.venue_id,
                Swipe.direction == SwipeDirection.LIKE,
            )
        )
    ).first()
    if not reverse_like:
        return None

    existing_match = session.exec(
        select(Match).where(
            and_(
                Match.venue_id == swipe.venue_id,
                or_(
                    and_(Match.user_a_id == swipe.user_id, Match.user_b_id == swipe.target_user_id),
                    and_(Match.user_a_id == swipe.target_user_id, Match.user_b_id == swipe.user_id),
                ),
            )
        )
    ).first()
    if existing_match:
        return existing_match

    user_a_id, user_b_id = sorted([swipe.user_id, swipe.target_user_id])
    match = Match(venue_id=swipe.venue_id, user_a_id=user_a_id, user_b_id=user_b_id)
    session.add(match)
    session.commit()
    session.refresh(match)
    return match


def send_partner_message(session: Session, venue_id: int, match_id: int, content: str) -> PartnerMessage:
    match = session.get(Match, match_id)
    if not match or match.venue_id != venue_id:
        raise HTTPException(status_code=404, detail="Match não encontrado para este local")

    sent_count = session.exec(
        select(PartnerMessage).where(and_(PartnerMessage.venue_id == venue_id, PartnerMessage.match_id == match_id))
    ).all()
    if len(sent_count) >= 3:
        raise HTTPException(status_code=400, detail="Limite de 3 mensagens promocionais por match atingido")

    message = PartnerMessage(venue_id=venue_id, match_id=match_id, content=content)
    session.add(message)
    session.commit()
    session.refresh(message)
    return message
