"""Hustle type and category models."""

from datetime import datetime
from enum import Enum
from typing import Optional, List

from sqlalchemy import String, Float, Integer, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class TrendDirection(str, Enum):
    STRONG_GROWTH = "strong_growth"  # Silný rast
    GROWTH = "growth"  # Rastie
    STABLE = "stable"  # Stabilný
    DECLINING = "declining"  # Klesá
    VOLATILE = "volatile"  # Volatilný


class HustleCategory(Base):
    """Categories for side hustle types."""

    __tablename__ = "hustle_categories"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    name_sk: Mapped[str] = mapped_column(String(100))  # Slovak name
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    icon: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)

    # Statistics
    total_businesses: Mapped[int] = mapped_column(Integer, default=0)
    trend: Mapped[TrendDirection] = mapped_column(default=TrendDirection.STABLE)

    # Relationships
    hustle_types: Mapped[List["HustleType"]] = relationship(back_populates="category")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )


class HustleType(Base):
    """Specific types of side hustles."""

    __tablename__ = "hustle_types"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("hustle_categories.id"))

    # Basic info
    name: Mapped[str] = mapped_column(String(200))
    name_sk: Mapped[str] = mapped_column(String(200))  # Slovak name
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    description_sk: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # Classification
    nace_codes: Mapped[Optional[List[str]]] = mapped_column(JSON, nullable=True)  # NACE classification
    trade_license_codes: Mapped[Optional[List[str]]] = mapped_column(JSON, nullable=True)  # Živnosť codes

    # Financial benchmarks
    avg_hourly_rate: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    min_price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    max_price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    avg_monthly_revenue: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    typical_margin: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # 0-1

    # Entry barriers (0-100 scale)
    startup_cost_score: Mapped[int] = mapped_column(Integer, default=30)  # 0-30 points
    requires_license: Mapped[bool] = mapped_column(default=False)  # +25 if true
    requires_education: Mapped[bool] = mapped_column(default=False)  # +20 if true
    requires_experience: Mapped[bool] = mapped_column(default=False)  # +15 if true
    requires_equipment: Mapped[bool] = mapped_column(default=False)  # +10 if true

    # Metadata
    keywords: Mapped[Optional[List[str]]] = mapped_column(JSON, nullable=True)
    related_services: Mapped[Optional[List[str]]] = mapped_column(JSON, nullable=True)

    # Relationships
    category: Mapped["HustleCategory"] = relationship(back_populates="hustle_types")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    @property
    def entry_barrier_score(self) -> int:
        """Calculate total entry barrier score (0-100)."""
        score = self.startup_cost_score
        if self.requires_license:
            score += 25
        if self.requires_education:
            score += 20
        if self.requires_experience:
            score += 15
        if self.requires_equipment:
            score += 10
        return min(score, 100)
