"""Grant and funding opportunity models."""

from datetime import datetime, date
from enum import Enum
from typing import Optional, List

from sqlalchemy import String, Float, Integer, Text, DateTime, Date, Boolean, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Enum as SQLEnum

from app.db.database import Base


class GrantType(str, Enum):
    UPSVR = "upsvr"  # ÚPSVaR príspevky
    SBA = "sba"  # SBA mikropôžičky
    EU_FUNDS = "eu_funds"  # Program Slovensko / Eurofondy
    RECOVERY_PLAN = "recovery_plan"  # Plán obnovy
    PRIVATE = "private"  # Súkromné nadácie


class GrantStatus(str, Enum):
    OPEN = "open"
    UPCOMING = "upcoming"
    CLOSED = "closed"


class Grant(Base):
    """Available grants and funding opportunities."""

    __tablename__ = "grants"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    # Basic info
    name: Mapped[str] = mapped_column(String(300))
    name_sk: Mapped[str] = mapped_column(String(300))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    description_sk: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # Type and status
    grant_type: Mapped[GrantType] = mapped_column(SQLEnum(GrantType))
    status: Mapped[GrantStatus] = mapped_column(SQLEnum(GrantStatus), default=GrantStatus.OPEN)

    # Funding
    min_amount: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    max_amount: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    total_budget: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    # Timeline
    application_start: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    application_deadline: Mapped[Optional[date]] = mapped_column(Date, nullable=True)

    # Eligibility
    eligible_regions: Mapped[Optional[List[str]]] = mapped_column(JSON, nullable=True)
    eligible_hustle_types: Mapped[Optional[List[int]]] = mapped_column(JSON, nullable=True)
    min_unemployment_months: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    requires_business_plan: Mapped[bool] = mapped_column(Boolean, default=False)
    max_business_age_months: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)

    # Source
    source_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    provider: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)

    # Relationships
    requirements: Mapped[List["GrantRequirement"]] = relationship(back_populates="grant")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    @property
    def is_active(self) -> bool:
        """Check if grant is currently accepting applications."""
        if self.status != GrantStatus.OPEN:
            return False
        today = date.today()
        if self.application_start and today < self.application_start:
            return False
        if self.application_deadline and today > self.application_deadline:
            return False
        return True


class GrantRequirement(Base):
    """Requirements for grant eligibility."""

    __tablename__ = "grant_requirements"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    grant_id: Mapped[int] = mapped_column(ForeignKey("grants.id"))

    # Requirement
    description: Mapped[str] = mapped_column(Text)
    description_sk: Mapped[str] = mapped_column(Text)
    is_mandatory: Mapped[bool] = mapped_column(Boolean, default=True)

    # Relationships
    grant: Mapped["Grant"] = relationship(back_populates="requirements")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
