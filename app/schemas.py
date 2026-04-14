from datetime import datetime
from typing import List

from pydantic import BaseModel, Field

from app.models import SwipeDirection


class UserCreate(BaseModel):
    name: str
    bio: str = ""
    sexuality: str = ""
    preferences: str = ""
    photos: List[str] = Field(default_factory=list)


class VenueCreate(BaseModel):
    partner_name: str
    venue_name: str
    latitude: float
    longitude: float
    radius_meters: int = 150


class QRTokenCreate(BaseModel):
    expires_in_minutes: int = 15


class CheckInScan(BaseModel):
    user_id: int
    qr_token: str
    latitude: float
    longitude: float


class SwipeCreate(BaseModel):
    user_id: int
    target_user_id: int
    venue_id: int
    direction: SwipeDirection


class PartnerMessageCreate(BaseModel):
    venue_id: int
    match_id: int
    content: str


class BasicResponse(BaseModel):
    message: str


class QRTokenResponse(BaseModel):
    venue_id: int
    token: str
    expires_at: datetime


class MatchResponse(BaseModel):
    id: int
    venue_id: int
    user_a_id: int
    user_b_id: int
    created_at: datetime
