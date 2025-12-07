"""Hustle type and category schemas."""

from typing import Optional, List

from pydantic import BaseModel

from app.models.hustle import TrendDirection


class HustleCategoryBase(BaseModel):
    name: str
    name_sk: str
    description: Optional[str] = None
    icon: Optional[str] = None


class HustleCategoryRead(HustleCategoryBase):
    id: int
    total_businesses: int
    trend: TrendDirection

    class Config:
        from_attributes = True


class HustleTypeBase(BaseModel):
    name: str
    name_sk: str
    description: Optional[str] = None
    description_sk: Optional[str] = None


class HustleTypeRead(HustleTypeBase):
    id: int
    category_id: int
    avg_hourly_rate: Optional[float] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    entry_barrier_score: int

    class Config:
        from_attributes = True


class HustleTypeDetail(HustleTypeRead):
    nace_codes: Optional[List[str]] = None
    trade_license_codes: Optional[List[str]] = None
    avg_monthly_revenue: Optional[float] = None
    typical_margin: Optional[float] = None
    startup_cost_score: int
    requires_license: bool
    requires_education: bool
    requires_experience: bool
    requires_equipment: bool
    keywords: Optional[List[str]] = None
    related_services: Optional[List[str]] = None
    category: HustleCategoryRead

    class Config:
        from_attributes = True
