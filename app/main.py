from fastapi import Depends, FastAPI
from sqlmodel import Session, select

from app.database import create_db_and_tables, get_session
from app.models import Match, PartnerMessage, Swipe, User, Venue
from app.schemas import (
    BasicResponse,
    CheckInScan,
    MatchResponse,
    PartnerMessageCreate,
    QRTokenCreate,
    QRTokenResponse,
    SwipeCreate,
    UserCreate,
    VenueCreate,
)
from app.services import create_qr_token, create_swipe, discover_users_in_venue, perform_checkin, send_partner_message

app = FastAPI(
    title="MatchSpot API",
    description="Dating contextual por local parceiro com check-in via QR e GPS",
    version="0.1.0",
)


@app.on_event("startup")
def on_startup() -> None:
    create_db_and_tables()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/users", response_model=User)
def create_user(payload: UserCreate, session: Session = Depends(get_session)) -> User:
    user = User(
        name=payload.name,
        bio=payload.bio,
        sexuality=payload.sexuality,
        preferences=payload.preferences,
        photos_csv=",".join(payload.photos),
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@app.post("/venues", response_model=Venue)
def create_venue(payload: VenueCreate, session: Session = Depends(get_session)) -> Venue:
    venue = Venue(**payload.model_dump())
    session.add(venue)
    session.commit()
    session.refresh(venue)
    return venue


@app.post("/venues/{venue_id}/qr-tokens", response_model=QRTokenResponse)
def generate_qr_token(venue_id: int, payload: QRTokenCreate, session: Session = Depends(get_session)) -> QRTokenResponse:
    qr = create_qr_token(session, venue_id=venue_id, expires_in_minutes=payload.expires_in_minutes)
    return QRTokenResponse(venue_id=venue_id, token=qr.token, expires_at=qr.expires_at)


@app.post("/checkins/scan", response_model=BasicResponse)
def scan_checkin(payload: CheckInScan, session: Session = Depends(get_session)) -> BasicResponse:
    checkin = perform_checkin(
        session,
        user_id=payload.user_id,
        qr_token=payload.qr_token,
        latitude=payload.latitude,
        longitude=payload.longitude,
    )
    return BasicResponse(message=f"Check-in confirmado no local {checkin.venue_id} até {checkin.expires_at.isoformat()} UTC")


@app.get("/venues/{venue_id}/discover", response_model=list[User])
def discover(venue_id: int, user_id: int, session: Session = Depends(get_session)):
    return discover_users_in_venue(session, venue_id=venue_id, user_id=user_id)


@app.post("/swipes", response_model=BasicResponse)
def swipe(payload: SwipeCreate, session: Session = Depends(get_session)) -> BasicResponse:
    match = create_swipe(session, Swipe(**payload.model_dump()))
    if match:
        return BasicResponse(message=f"Match criado! match_id={match.id}")
    return BasicResponse(message="Swipe registrado")


@app.get("/users/{user_id}/matches", response_model=list[MatchResponse])
def list_matches(user_id: int, session: Session = Depends(get_session)):
    matches = session.exec(select(Match).where((Match.user_a_id == user_id) | (Match.user_b_id == user_id))).all()
    return [
        MatchResponse(id=m.id, venue_id=m.venue_id, user_a_id=m.user_a_id, user_b_id=m.user_b_id, created_at=m.created_at)
        for m in matches
    ]


@app.post("/partner/messages", response_model=PartnerMessage)
def partner_message(payload: PartnerMessageCreate, session: Session = Depends(get_session)):
    return send_partner_message(
        session,
        venue_id=payload.venue_id,
        match_id=payload.match_id,
        content=payload.content,
    )
