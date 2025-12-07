"""Opportunity and scoring models."""

from datetime import datetime
from typing import Optional

from sqlalchemy import Float, Integer, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class Opportunity(Base):
    """Calculated opportunity for a hustle type in a region."""

    __tablename__ = "opportunities"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    hustle_type_id: Mapped[int] = mapped_column(ForeignKey("hustle_types.id"))
    region_id: Mapped[int] = mapped_column(ForeignKey("regions.id"))

    # Main score
    opportunity_score: Mapped[float] = mapped_column(Float, default=0.0)

    # Component scores (0-100)
    demand_score: Mapped[float] = mapped_column(Float, default=0.0)
    competition_score: Mapped[float] = mapped_column(Float, default=0.0)
    profitability_score: Mapped[float] = mapped_column(Float, default=0.0)
    trend_score: Mapped[float] = mapped_column(Float, default=0.0)
    barrier_score: Mapped[float] = mapped_column(Float, default=0.0)

    # Confidence level (0-1)
    confidence: Mapped[float] = mapped_column(Float, default=0.5)

    # Rank within region
    rank_in_region: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)

    # Financial estimates
    estimated_monthly_revenue: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    estimated_monthly_profit: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    # Metadata
    calculation_notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    calculated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )


class OpportunityScore(Base):
    """Historical opportunity scores for trend analysis."""

    __tablename__ = "opportunity_scores_history"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    hustle_type_id: Mapped[int] = mapped_column(ForeignKey("hustle_types.id"))
    region_id: Mapped[int] = mapped_column(ForeignKey("regions.id"))

    score: Mapped[float] = mapped_column(Float)
    demand_score: Mapped[float] = mapped_column(Float)
    competition_score: Mapped[float] = mapped_column(Float)

    recorded_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
