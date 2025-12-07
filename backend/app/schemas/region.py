"""Region and regional statistics schemas."""

from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel


class RegionBase(BaseModel):
    name: str
    code: str
    type: str  # "kraj" or "okres"


class RegionRead(RegionBase):
    id: int
    parent_id: Optional[int] = None
    population: Optional[int] = None
    avg_salary: Optional[float] = None
    unemployment_rate: Optional[float] = None
    center_lat: Optional[float] = None
    center_lng: Optional[float] = None

    class Config:
        from_attributes = True


class RegionWithChildren(RegionRead):
    children: List[RegionRead] = []


class RegionStatsRead(BaseModel):
    id: int
    region_id: int
    hustle_type_id: int

    # Competition
    provider_count: int
    providers_per_10k: float
    new_providers_30d: int

    # Demand
    demand_count_30d: int
    demand_trend_12m: float

    # Pricing
    avg_price: Optional[float] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None

    # Scores
    demand_index: float
    competition_index: float
    profitability_index: float
    trend_score: float

    data_updated_at: datetime

    class Config:
        from_attributes = True
