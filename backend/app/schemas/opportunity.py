"""Opportunity and scoring schemas."""

from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, Field


class OpportunityFilter(BaseModel):
    """Filters for opportunity search."""
    region_id: Optional[int] = None
    category_id: Optional[int] = None
    min_score: float = Field(default=0, ge=0, le=100)
    max_barrier_score: float = Field(default=100, ge=0, le=100)
    sort_by: str = Field(default="score", pattern="^(score|demand|profitability|trend)$")
    limit: int = Field(default=20, ge=1, le=100)
    offset: int = Field(default=0, ge=0)


class OpportunityRead(BaseModel):
    """Basic opportunity data."""
    id: int
    hustle_type_id: int
    hustle_type_name: str
    hustle_type_name_sk: str
    region_id: int
    region_name: str

    opportunity_score: float = Field(ge=0, le=100)
    rank_in_region: Optional[int] = None

    # Financial estimates
    estimated_monthly_revenue: Optional[float] = None
    estimated_monthly_profit: Optional[float] = None

    calculated_at: datetime


class OpportunityDetail(OpportunityRead):
    """Detailed opportunity with all component scores."""
    demand_score: float
    competition_score: float
    profitability_score: float
    trend_score: float
    barrier_score: float
    confidence: float

    # Pricing info
    price_min: Optional[float] = None
    price_avg: Optional[float] = None
    price_max: Optional[float] = None

    # Competition info
    competitor_count: int = 0
    competitors_per_10k: float = 0.0

    # Demand info
    demand_count_30d: int = 0
    demand_trend_12m: float = 0.0

    calculation_notes: Optional[str] = None


class OpportunityMapPoint(BaseModel):
    """Lightweight data for map markers."""
    region_id: int
    region_code: str
    region_name: str
    lat: float
    lng: float
    top_score: float
    top_hustle_name: str
    opportunity_count: int


class OpportunityHeatmapData(BaseModel):
    """Aggregated data for heatmap visualization."""
    regions: List[OpportunityMapPoint]
    min_score: float
    max_score: float
    hustle_type_id: Optional[int] = None
