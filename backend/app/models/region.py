"""Region and regional statistics models."""

from datetime import datetime
from typing import Optional, List

from sqlalchemy import String, Float, Integer, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Region(Base):
    """Slovak regions (Kraje) and districts (Okresy)."""

    __tablename__ = "regions"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    parent_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("regions.id"), nullable=True
    )

    # Basic info
    name: Mapped[str] = mapped_column(String(100))
    code: Mapped[str] = mapped_column(String(10), unique=True)  # e.g., "BA", "KE", "BA-I"
    type: Mapped[str] = mapped_column(String(20))  # "kraj" or "okres"

    # Demographics
    population: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    area_km2: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    avg_salary: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    unemployment_rate: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    # GeoJSON for map rendering
    geojson: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    center_lat: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    center_lng: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    # Relationships
    parent: Mapped[Optional["Region"]] = relationship(
        "Region", remote_side=[id], backref="children"
    )
    stats: Mapped[List["RegionStats"]] = relationship(back_populates="region")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )


class RegionStats(Base):
    """Statistics for a specific hustle type in a region."""

    __tablename__ = "region_stats"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    region_id: Mapped[int] = mapped_column(ForeignKey("regions.id"))
    hustle_type_id: Mapped[int] = mapped_column(ForeignKey("hustle_types.id"))

    # Competition metrics
    provider_count: Mapped[int] = mapped_column(Integer, default=0)
    providers_per_10k: Mapped[float] = mapped_column(Float, default=0.0)
    new_providers_30d: Mapped[int] = mapped_column(Integer, default=0)

    # Demand metrics
    demand_count_30d: Mapped[int] = mapped_column(Integer, default=0)
    demand_trend_12m: Mapped[float] = mapped_column(Float, default=0.0)  # Percentage change

    # Pricing
    avg_price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    min_price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    max_price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    # Calculated scores (0-100)
    demand_index: Mapped[float] = mapped_column(Float, default=50.0)
    competition_index: Mapped[float] = mapped_column(Float, default=50.0)
    profitability_index: Mapped[float] = mapped_column(Float, default=50.0)
    trend_score: Mapped[float] = mapped_column(Float, default=60.0)

    # Relationships
    region: Mapped["Region"] = relationship(back_populates="stats")

    # Timestamp for data freshness
    data_updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
