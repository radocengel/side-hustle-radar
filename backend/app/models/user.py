"""User model for authentication and profiles."""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import String, Boolean, DateTime, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class SubscriptionTier(str, Enum):
    FREE = "free"
    STARTER = "starter"
    PRO = "pro"
    BUSINESS = "business"


class UserSegment(str, Enum):
    EMPLOYEE = "employee"  # Zamestnanec s ambíciou
    STUDENT = "student"  # Študent/Absolvent
    PARENT = "parent"  # Rodič na materskej
    CRAFTSMAN = "craftsman"  # Remeselník


class User(Base):
    """User model for platform users."""

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    # Profile
    segment: Mapped[Optional[UserSegment]] = mapped_column(
        SQLEnum(UserSegment), nullable=True
    )
    region_id: Mapped[Optional[int]] = mapped_column(nullable=True)

    # Subscription
    subscription_tier: Mapped[SubscriptionTier] = mapped_column(
        SQLEnum(SubscriptionTier), default=SubscriptionTier.FREE
    )
    subscription_expires: Mapped[Optional[datetime]] = mapped_column(
        DateTime, nullable=True
    )

    # Usage tracking
    checks_used_this_month: Mapped[int] = mapped_column(default=0)
    last_check_reset: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def can_use_radar(self) -> bool:
        """Check if user can use the opportunity radar based on subscription."""
        if self.subscription_tier == SubscriptionTier.FREE:
            return self.checks_used_this_month < 3
        return True

    def get_api_limit(self) -> int:
        """Get API call limit based on subscription tier."""
        limits = {
            SubscriptionTier.FREE: 3,
            SubscriptionTier.STARTER: 100,
            SubscriptionTier.PRO: 1000,
            SubscriptionTier.BUSINESS: -1,  # Unlimited
        }
        return limits.get(self.subscription_tier, 3)
