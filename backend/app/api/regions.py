"""Regions API endpoints."""

from typing import List, Optional

from fastapi import APIRouter, Query

from app.schemas.region import RegionRead, RegionWithChildren

router = APIRouter(prefix="/regions", tags=["regions"])


# Slovak regions (Kraje) data
SLOVAK_REGIONS = [
    {
        "id": 1,
        "code": "BA",
        "name": "Bratislavský kraj",
        "type": "kraj",
        "parent_id": None,
        "population": 677024,
        "area_km2": 2052.6,
        "avg_salary": 1650,
        "unemployment_rate": 2.8,
        "center_lat": 48.1486,
        "center_lng": 17.1077,
    },
    {
        "id": 2,
        "code": "TT",
        "name": "Trnavský kraj",
        "type": "kraj",
        "parent_id": None,
        "population": 565324,
        "area_km2": 4146.3,
        "avg_salary": 1280,
        "unemployment_rate": 3.5,
        "center_lat": 48.3774,
        "center_lng": 17.5877,
    },
    {
        "id": 3,
        "code": "TN",
        "name": "Trenčiansky kraj",
        "type": "kraj",
        "parent_id": None,
        "population": 584569,
        "area_km2": 4501.9,
        "avg_salary": 1220,
        "unemployment_rate": 3.2,
        "center_lat": 48.8945,
        "center_lng": 18.0444,
    },
    {
        "id": 4,
        "code": "NR",
        "name": "Nitriansky kraj",
        "type": "kraj",
        "parent_id": None,
        "population": 674306,
        "area_km2": 6343.8,
        "avg_salary": 1180,
        "unemployment_rate": 4.2,
        "center_lat": 48.3069,
        "center_lng": 18.0864,
    },
    {
        "id": 5,
        "code": "ZA",
        "name": "Žilinský kraj",
        "type": "kraj",
        "parent_id": None,
        "population": 691509,
        "area_km2": 6788.4,
        "avg_salary": 1200,
        "unemployment_rate": 4.5,
        "center_lat": 49.2231,
        "center_lng": 18.7394,
    },
    {
        "id": 6,
        "code": "BB",
        "name": "Banskobystrický kraj",
        "type": "kraj",
        "parent_id": None,
        "population": 645276,
        "area_km2": 9454.0,
        "avg_salary": 1150,
        "unemployment_rate": 6.8,
        "center_lat": 48.7395,
        "center_lng": 19.1533,
    },
    {
        "id": 7,
        "code": "PO",
        "name": "Prešovský kraj",
        "type": "kraj",
        "parent_id": None,
        "population": 827028,
        "area_km2": 8974.5,
        "avg_salary": 1100,
        "unemployment_rate": 8.5,
        "center_lat": 49.0018,
        "center_lng": 21.2393,
    },
    {
        "id": 8,
        "code": "KE",
        "name": "Košický kraj",
        "type": "kraj",
        "parent_id": None,
        "population": 801460,
        "area_km2": 6754.9,
        "avg_salary": 1180,
        "unemployment_rate": 7.2,
        "center_lat": 48.7164,
        "center_lng": 21.2611,
    },
]

# Okresy (districts) - sample
SLOVAK_DISTRICTS = [
    {"id": 101, "code": "BA-I", "name": "Bratislava I", "type": "okres", "parent_id": 1, "population": 44798},
    {"id": 102, "code": "BA-II", "name": "Bratislava II", "type": "okres", "parent_id": 1, "population": 115538},
    {"id": 103, "code": "BA-III", "name": "Bratislava III", "type": "okres", "parent_id": 1, "population": 65867},
    {"id": 104, "code": "BA-IV", "name": "Bratislava IV", "type": "okres", "parent_id": 1, "population": 99506},
    {"id": 105, "code": "BA-V", "name": "Bratislava V", "type": "okres", "parent_id": 1, "population": 124050},
    {"id": 201, "code": "KE-I", "name": "Košice I", "type": "okres", "parent_id": 8, "population": 67842},
    {"id": 202, "code": "KE-II", "name": "Košice II", "type": "okres", "parent_id": 8, "population": 83040},
    {"id": 203, "code": "KE-III", "name": "Košice III", "type": "okres", "parent_id": 8, "population": 30346},
    {"id": 204, "code": "KE-IV", "name": "Košice IV", "type": "okres", "parent_id": 8, "population": 61245},
]


@router.get("/", response_model=List[RegionRead])
async def list_regions(
    type: Optional[str] = Query(None, description="Filter by type: kraj or okres"),
    parent_id: Optional[int] = Query(None, description="Filter by parent region ID"),
):
    """List all regions (kraje) and districts (okresy)."""
    all_regions = SLOVAK_REGIONS + SLOVAK_DISTRICTS

    if type:
        all_regions = [r for r in all_regions if r["type"] == type]

    if parent_id:
        all_regions = [r for r in all_regions if r.get("parent_id") == parent_id]

    return [
        RegionRead(
            id=r["id"],
            name=r["name"],
            code=r["code"],
            type=r["type"],
            parent_id=r.get("parent_id"),
            population=r.get("population"),
            avg_salary=r.get("avg_salary"),
            unemployment_rate=r.get("unemployment_rate"),
            center_lat=r.get("center_lat"),
            center_lng=r.get("center_lng"),
        )
        for r in all_regions
    ]


@router.get("/kraje", response_model=List[RegionWithChildren])
async def list_kraje_with_districts():
    """List all kraje with their districts."""
    result = []

    for kraj in SLOVAK_REGIONS:
        children = [
            RegionRead(
                id=d["id"],
                name=d["name"],
                code=d["code"],
                type=d["type"],
                parent_id=d.get("parent_id"),
                population=d.get("population"),
            )
            for d in SLOVAK_DISTRICTS
            if d.get("parent_id") == kraj["id"]
        ]

        result.append(RegionWithChildren(
            id=kraj["id"],
            name=kraj["name"],
            code=kraj["code"],
            type=kraj["type"],
            population=kraj.get("population"),
            avg_salary=kraj.get("avg_salary"),
            unemployment_rate=kraj.get("unemployment_rate"),
            center_lat=kraj.get("center_lat"),
            center_lng=kraj.get("center_lng"),
            children=children,
        ))

    return result


@router.get("/{region_id}")
async def get_region_detail(region_id: int):
    """Get detailed region information with statistics."""
    all_regions = SLOVAK_REGIONS + SLOVAK_DISTRICTS
    region = next((r for r in all_regions if r["id"] == region_id), None)

    if not region:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Region not found")

    # Get children if it's a kraj
    children = []
    if region["type"] == "kraj":
        children = [d for d in SLOVAK_DISTRICTS if d.get("parent_id") == region_id]

    # Sample statistics
    return {
        **region,
        "children": children,
        "statistics": {
            "total_businesses": 45000 if region["type"] == "kraj" else 5000,
            "new_businesses_30d": 120 if region["type"] == "kraj" else 15,
            "avg_business_age_years": 5.2,
            "top_categories": [
                {"name": "IT služby", "count": 3500},
                {"name": "Poradenstvo", "count": 2800},
                {"name": "Kreatívne služby", "count": 2100},
            ],
        },
    }


@router.get("/{region_id}/opportunities")
async def get_region_opportunities(
    region_id: int,
    limit: int = Query(10, ge=1, le=50),
):
    """Get top opportunities for a specific region."""
    # Import from opportunities module
    from app.api.opportunities import SAMPLE_OPPORTUNITIES

    opportunities = [
        o for o in SAMPLE_OPPORTUNITIES
        if o["region_id"] == region_id
    ]

    opportunities.sort(key=lambda x: x["opportunity_score"], reverse=True)

    return {
        "region_id": region_id,
        "total_opportunities": len(opportunities),
        "top_opportunities": opportunities[:limit],
    }
