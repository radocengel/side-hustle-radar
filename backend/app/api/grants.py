"""Grant Matcher API endpoints."""

from typing import List, Optional

from fastapi import APIRouter, Query

from app.schemas.grant import GrantRead, GrantDetail, GrantMatch, GrantMatchCriteria
from app.services.grant_matcher import GrantMatcherService, SAMPLE_GRANTS

router = APIRouter(prefix="/grants", tags=["grants"])


@router.get("/", response_model=List[GrantRead])
async def list_grants(
    grant_type: Optional[str] = Query(None, description="Filter by type: upsvr, sba, eu_funds, recovery_plan, private"),
    status: str = Query("open", description="Filter by status: open, upcoming, closed"),
    min_amount: Optional[float] = Query(None, description="Minimum grant amount"),
    max_amount: Optional[float] = Query(None, description="Maximum grant amount"),
):
    """
    List available grants with filtering.
    """
    results = SAMPLE_GRANTS.copy()

    if grant_type:
        results = [g for g in results if g["grant_type"] == grant_type]

    if status:
        results = [g for g in results if g["status"] == status]

    if min_amount:
        results = [g for g in results if g.get("max_amount", 0) >= min_amount]

    if max_amount:
        results = [g for g in results if g.get("min_amount", 0) <= max_amount]

    return [
        GrantRead(
            id=g["id"],
            name=g["name"],
            name_sk=g["name_sk"],
            grant_type=g["grant_type"],
            status=g["status"],
            min_amount=g.get("min_amount"),
            max_amount=g.get("max_amount"),
            provider=g.get("provider"),
        )
        for g in results
    ]


@router.get("/match", response_model=List[GrantMatch])
async def match_grants(
    region_code: Optional[str] = Query(None, description="User's region code (BA, KE, etc.)"),
    hustle_type_id: Optional[int] = Query(None, description="Target hustle type ID"),
    is_unemployed: bool = Query(False, description="Is user currently unemployed?"),
    unemployment_months: int = Query(0, description="Months unemployed"),
    has_existing_business: bool = Query(False, description="Has existing business?"),
    business_age_months: int = Query(0, description="Business age in months"),
    only_eligible: bool = Query(False, description="Show only eligible grants"),
):
    """
    Match grants to user profile.

    Returns grants sorted by match score with eligibility status.
    """
    service = GrantMatcherService()

    criteria = GrantMatchCriteria(
        region_code=region_code,
        hustle_type_id=hustle_type_id,
        is_unemployed=is_unemployed,
        unemployment_months=unemployment_months,
        has_existing_business=has_existing_business,
        business_age_months=business_age_months,
    )

    matches = service.match_all_grants(
        SAMPLE_GRANTS,
        criteria,
        only_eligible=only_eligible,
    )

    return matches


@router.get("/recommendations")
async def get_grant_recommendations(
    region_code: Optional[str] = Query(None),
    hustle_type_id: Optional[int] = Query(None),
    is_unemployed: bool = Query(False),
    unemployment_months: int = Query(0),
    limit: int = Query(3, ge=1, le=10),
):
    """
    Get top grant recommendations for user.
    """
    service = GrantMatcherService()

    criteria = GrantMatchCriteria(
        region_code=region_code,
        hustle_type_id=hustle_type_id,
        is_unemployed=is_unemployed,
        unemployment_months=unemployment_months,
    )

    recommendations = service.get_recommended_grants(
        SAMPLE_GRANTS,
        criteria,
        limit=limit,
    )

    return {
        "criteria": {
            "region": region_code,
            "hustle_type_id": hustle_type_id,
            "unemployed": is_unemployed,
        },
        "recommendations": recommendations,
        "total_available": len(SAMPLE_GRANTS),
    }


@router.get("/{grant_id}")
async def get_grant_detail(grant_id: int):
    """Get detailed grant information."""
    grant = next((g for g in SAMPLE_GRANTS if g["id"] == grant_id), None)

    if not grant:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Grant not found")

    return {
        **grant,
        "requirements": [
            {
                "description_sk": "Byť evidovaný na úrade práce min. 3 mesiace" if grant.get("min_unemployment_months") else None,
                "is_mandatory": True,
            },
            {
                "description_sk": "Predložiť podnikateľský plán" if grant.get("requires_business_plan") else None,
                "is_mandatory": True,
            },
        ],
        "application_steps": [
            "Registrácia na portáli",
            "Vyplnenie žiadosti",
            "Priloženie dokumentov",
            "Odoslanie žiadosti",
            "Čakanie na schválenie",
        ],
    }
