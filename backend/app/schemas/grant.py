"""Grant and funding schemas."""

from datetime import date, datetime
from typing import Optional, List

from pydantic import BaseModel

from app.models.grant import GrantType, GrantStatus


class GrantRequirementRead(BaseModel):
    id: int
    description: str
    description_sk: str
    is_mandatory: bool

    class Config:
        from_attributes = True


class GrantRead(BaseModel):
    """Basic grant information."""
    id: int
    name: str
    name_sk: str
    grant_type: GrantType
    status: GrantStatus

    min_amount: Optional[float] = None
    max_amount: Optional[float] = None

    application_deadline: Optional[date] = None
    provider: Optional[str] = None

    class Config:
        from_attributes = True


class GrantDetail(GrantRead):
    """Detailed grant information."""
    description: Optional[str] = None
    description_sk: Optional[str] = None
    total_budget: Optional[float] = None
    application_start: Optional[date] = None

    eligible_regions: Optional[List[str]] = None
    min_unemployment_months: Optional[int] = None
    requires_business_plan: bool
    max_business_age_months: Optional[int] = None

    source_url: Optional[str] = None
    requirements: List[GrantRequirementRead] = []

    created_at: datetime
    updated_at: datetime


class GrantMatchCriteria(BaseModel):
    """User criteria for grant matching."""
    region_code: Optional[str] = None
    hustle_type_id: Optional[int] = None
    is_unemployed: bool = False
    unemployment_months: int = 0
    has_existing_business: bool = False
    business_age_months: int = 0


class GrantMatch(BaseModel):
    """Grant with match score."""
    grant: GrantRead
    match_score: float  # 0-100
    eligible: bool
    missing_requirements: List[str] = []
    notes: Optional[str] = None
