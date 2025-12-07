"""User-related Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr

from app.models.user import SubscriptionTier, UserSegment


class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None
    segment: Optional[UserSegment] = None
    region_id: Optional[int] = None


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    segment: Optional[UserSegment] = None
    region_id: Optional[int] = None


class UserRead(UserBase):
    id: int
    subscription_tier: SubscriptionTier
    checks_used_this_month: int
    is_active: bool
    is_verified: bool
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    email: Optional[str] = None
    user_id: Optional[int] = None
