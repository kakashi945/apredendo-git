from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlmodel import Field, SQLModel


class SwipeDirection(str, Enum):
    LIKE = "like"
    PASS = "pass"


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    bio: str = ""
    sexuality: str = ""
    preferences: str = ""
    photos_csv: str = ""
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Venue(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    partner_name: str
    venue_name: str
    latitude: float
    longitude: float
    radius_meters: int = 150
    created_at: datetime = Field(default_factory=datetime.utcnow)


class VenueQRToken(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    venue_id: int = Field(index=True)
    token: str = Field(index=True, unique=True)
    expires_at: datetime
    created_at: datetime = Field(default_factory=datetime.utcnow)


class CheckIn(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(index=True)
    venue_id: int = Field(index=True)
    checked_in_at: datetime = Field(default_factory=datetime.utcnow)
    expires_at: datetime = Field(index=True)


class Swipe(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(index=True)
    target_user_id: int = Field(index=True)
    venue_id: int = Field(index=True)
    direction: SwipeDirection
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Match(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    venue_id: int = Field(index=True)
    user_a_id: int = Field(index=True)
    user_b_id: int = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class PartnerMessage(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    venue_id: int = Field(index=True)
    match_id: int = Field(index=True)
    content: str
    sent_at: datetime = Field(default_factory=datetime.utcnow)
