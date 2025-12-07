"""Opportunity Radar API endpoints."""

from typing import List, Optional

from fastapi import APIRouter, Depends, Query

from app.api.deps import get_current_user_id
from app.schemas.opportunity import (
    OpportunityRead,
    OpportunityDetail,
    OpportunityFilter,
    OpportunityHeatmapData,
    OpportunityMapPoint,
)
from app.services.scoring import OpportunityScoringService, ScoreComponents

router = APIRouter(prefix="/opportunities", tags=["opportunities"])


# Sample data for development
SAMPLE_OPPORTUNITIES = [
    {
        "id": 1,
        "hustle_type_id": 5,
        "hustle_type_name": "IT Services",
        "hustle_type_name_sk": "IT služby",
        "region_id": 1,
        "region_name": "Bratislavský kraj",
        "opportunity_score": 78.5,
        "rank_in_region": 1,
        "estimated_monthly_revenue": 2500,
        "estimated_monthly_profit": 1800,
        "demand_score": 85,
        "competition_score": 35,
        "profitability_score": 80,
        "trend_score": 90,
        "barrier_score": 25,
        "confidence": 0.85,
    },
    {
        "id": 2,
        "hustle_type_id": 9,
        "hustle_type_name": "Education & Coaching",
        "hustle_type_name_sk": "Vzdelávanie a koučing",
        "region_id": 1,
        "region_name": "Bratislavský kraj",
        "opportunity_score": 75.2,
        "rank_in_region": 2,
        "estimated_monthly_revenue": 1800,
        "estimated_monthly_profit": 1400,
        "demand_score": 80,
        "competition_score": 40,
        "profitability_score": 75,
        "trend_score": 85,
        "barrier_score": 30,
        "confidence": 0.80,
    },
    {
        "id": 3,
        "hustle_type_id": 6,
        "hustle_type_name": "Creative Services",
        "hustle_type_name_sk": "Kreatívne služby",
        "region_id": 2,
        "region_name": "Košický kraj",
        "opportunity_score": 72.8,
        "rank_in_region": 1,
        "estimated_monthly_revenue": 1500,
        "estimated_monthly_profit": 1100,
        "demand_score": 75,
        "competition_score": 30,
        "profitability_score": 70,
        "trend_score": 80,
        "barrier_score": 20,
        "confidence": 0.78,
    },
    {
        "id": 4,
        "hustle_type_id": 10,
        "hustle_type_name": "Fitness & Wellness",
        "hustle_type_name_sk": "Fitness a wellness",
        "region_id": 3,
        "region_name": "Prešovský kraj",
        "opportunity_score": 68.5,
        "rank_in_region": 1,
        "estimated_monthly_revenue": 1200,
        "estimated_monthly_profit": 850,
        "demand_score": 70,
        "competition_score": 45,
        "profitability_score": 65,
        "trend_score": 75,
        "barrier_score": 40,
        "confidence": 0.75,
    },
]

SAMPLE_REGIONS = [
    {"id": 1, "code": "BA", "name": "Bratislavský kraj", "lat": 48.1486, "lng": 17.1077},
    {"id": 2, "code": "KE", "name": "Košický kraj", "lat": 48.7164, "lng": 21.2611},
    {"id": 3, "code": "PO", "name": "Prešovský kraj", "lat": 49.0018, "lng": 21.2393},
    {"id": 4, "code": "BB", "name": "Banskobystrický kraj", "lat": 48.7395, "lng": 19.1533},
    {"id": 5, "code": "ZA", "name": "Žilinský kraj", "lat": 49.2231, "lng": 18.7394},
    {"id": 6, "code": "TN", "name": "Trenčiansky kraj", "lat": 48.8945, "lng": 18.0444},
    {"id": 7, "code": "TT", "name": "Trnavský kraj", "lat": 48.3774, "lng": 17.5877},
    {"id": 8, "code": "NR", "name": "Nitriansky kraj", "lat": 48.3069, "lng": 18.0864},
]


@router.get("/", response_model=List[OpportunityRead])
async def list_opportunities(
    region_id: Optional[int] = Query(None, description="Filter by region"),
    category_id: Optional[int] = Query(None, description="Filter by category"),
    min_score: float = Query(0, ge=0, le=100, description="Minimum opportunity score"),
    sort_by: str = Query("score", description="Sort by: score, demand, profitability, trend"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user_id: Optional[int] = Depends(get_current_user_id),
):
    """
    List opportunities with filtering and sorting.

    Free users: limited to 3 checks per month
    Paid users: unlimited access
    """
    # Filter sample data
    results = SAMPLE_OPPORTUNITIES.copy()

    if region_id:
        results = [o for o in results if o["region_id"] == region_id]

    if min_score > 0:
        results = [o for o in results if o["opportunity_score"] >= min_score]

    # Sort
    sort_key = {
        "score": "opportunity_score",
        "demand": "demand_score",
        "profitability": "profitability_score",
        "trend": "trend_score",
    }.get(sort_by, "opportunity_score")

    results.sort(key=lambda x: x.get(sort_key, 0), reverse=True)

    # Paginate
    results = results[offset:offset + limit]

    return [
        OpportunityRead(
            id=o["id"],
            hustle_type_id=o["hustle_type_id"],
            hustle_type_name=o["hustle_type_name"],
            hustle_type_name_sk=o["hustle_type_name_sk"],
            region_id=o["region_id"],
            region_name=o["region_name"],
            opportunity_score=o["opportunity_score"],
            rank_in_region=o.get("rank_in_region"),
            estimated_monthly_revenue=o.get("estimated_monthly_revenue"),
            estimated_monthly_profit=o.get("estimated_monthly_profit"),
            calculated_at="2025-12-07T12:00:00Z",
        )
        for o in results
    ]


@router.get("/heatmap", response_model=OpportunityHeatmapData)
async def get_heatmap_data(
    hustle_type_id: Optional[int] = Query(None, description="Filter by hustle type"),
    user_id: Optional[int] = Depends(get_current_user_id),
):
    """
    Get heatmap data for map visualization.

    Returns aggregated opportunity scores per region.
    """
    # Generate heatmap points from sample data
    region_scores = {}

    for opp in SAMPLE_OPPORTUNITIES:
        rid = opp["region_id"]
        if hustle_type_id and opp["hustle_type_id"] != hustle_type_id:
            continue

        if rid not in region_scores:
            region_scores[rid] = {
                "top_score": opp["opportunity_score"],
                "top_hustle": opp["hustle_type_name_sk"],
                "count": 1,
            }
        else:
            if opp["opportunity_score"] > region_scores[rid]["top_score"]:
                region_scores[rid]["top_score"] = opp["opportunity_score"]
                region_scores[rid]["top_hustle"] = opp["hustle_type_name_sk"]
            region_scores[rid]["count"] += 1

    points = []
    for region in SAMPLE_REGIONS:
        rid = region["id"]
        if rid in region_scores:
            points.append(OpportunityMapPoint(
                region_id=rid,
                region_code=region["code"],
                region_name=region["name"],
                lat=region["lat"],
                lng=region["lng"],
                top_score=region_scores[rid]["top_score"],
                top_hustle_name=region_scores[rid]["top_hustle"],
                opportunity_count=region_scores[rid]["count"],
            ))

    scores = [p.top_score for p in points] if points else [0]

    return OpportunityHeatmapData(
        regions=points,
        min_score=min(scores),
        max_score=max(scores),
        hustle_type_id=hustle_type_id,
    )


@router.get("/{opportunity_id}", response_model=OpportunityDetail)
async def get_opportunity_detail(
    opportunity_id: int,
    user_id: Optional[int] = Depends(get_current_user_id),
):
    """Get detailed information about a specific opportunity."""
    # Find in sample data
    opp = next((o for o in SAMPLE_OPPORTUNITIES if o["id"] == opportunity_id), None)

    if not opp:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Opportunity not found")

    return OpportunityDetail(
        id=opp["id"],
        hustle_type_id=opp["hustle_type_id"],
        hustle_type_name=opp["hustle_type_name"],
        hustle_type_name_sk=opp["hustle_type_name_sk"],
        region_id=opp["region_id"],
        region_name=opp["region_name"],
        opportunity_score=opp["opportunity_score"],
        rank_in_region=opp.get("rank_in_region"),
        estimated_monthly_revenue=opp.get("estimated_monthly_revenue"),
        estimated_monthly_profit=opp.get("estimated_monthly_profit"),
        calculated_at="2025-12-07T12:00:00Z",
        demand_score=opp["demand_score"],
        competition_score=opp["competition_score"],
        profitability_score=opp["profitability_score"],
        trend_score=opp["trend_score"],
        barrier_score=opp["barrier_score"],
        confidence=opp["confidence"],
        competitor_count=45,
        competitors_per_10k=7.2,
        demand_count_30d=128,
        demand_trend_12m=15.5,
    )


@router.post("/calculate-score")
async def calculate_custom_score(
    demand_count: int = Query(..., ge=0, description="Demand count in last 30 days"),
    providers_per_10k: float = Query(..., ge=0, description="Providers per 10k population"),
    estimated_margin: float = Query(..., ge=0, le=1, description="Estimated profit margin (0-1)"),
    demand_trend: float = Query(..., description="12-month demand trend (%)"),
    startup_cost: int = Query(20, ge=0, le=30, description="Startup cost score (0-30)"),
    requires_license: bool = Query(False),
    requires_education: bool = Query(False),
    requires_experience: bool = Query(False),
    requires_equipment: bool = Query(False),
):
    """
    Calculate opportunity score with custom parameters.

    Useful for users to test different scenarios.
    """
    from app.services.scoring import calculate_opportunity_score

    result = calculate_opportunity_score(
        demand_count_30d=demand_count,
        providers_per_10k=providers_per_10k,
        estimated_margin=estimated_margin,
        demand_trend_12m=demand_trend,
        startup_cost_score=startup_cost,
        requires_license=requires_license,
        requires_education=requires_education,
        requires_experience=requires_experience,
        requires_equipment=requires_equipment,
    )

    return {
        "opportunity_score": result.total_score,
        "interpretation": result.interpretation,
        "components": {
            "demand": result.demand_contribution,
            "competition": result.competition_contribution,
            "profitability": result.profitability_contribution,
            "trend": result.trend_contribution,
            "barriers": result.barrier_contribution,
        },
        "confidence": result.confidence,
    }
