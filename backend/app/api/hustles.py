"""Hustle types and categories API endpoints."""

from typing import List, Optional

from fastapi import APIRouter, Query

from app.schemas.hustle import HustleCategoryRead, HustleTypeRead, HustleTypeDetail
from app.models.hustle import TrendDirection

router = APIRouter(prefix="/hustles", tags=["hustles"])


# Sample data - Top 10 hustles from the business plan
SAMPLE_CATEGORIES = [
    {"id": 1, "name": "Construction", "name_sk": "Stavebníctvo", "icon": "building", "total_businesses": 104148, "trend": TrendDirection.STABLE},
    {"id": 2, "name": "Retail/Wholesale", "name_sk": "Veľko/maloobchod", "icon": "shopping-cart", "total_businesses": 68500, "trend": TrendDirection.DECLINING},
    {"id": 3, "name": "Consulting", "name_sk": "Poradenstvo a konzultácie", "icon": "briefcase", "total_businesses": 42300, "trend": TrendDirection.GROWTH},
    {"id": 4, "name": "Transport & Logistics", "name_sk": "Doprava a logistika", "icon": "truck", "total_businesses": 35200, "trend": TrendDirection.GROWTH},
    {"id": 5, "name": "IT Services", "name_sk": "IT služby", "icon": "code", "total_businesses": 31800, "trend": TrendDirection.STRONG_GROWTH},
    {"id": 6, "name": "Creative Services", "name_sk": "Kreatívne služby", "icon": "palette", "total_businesses": 28100, "trend": TrendDirection.GROWTH},
    {"id": 7, "name": "Gastronomy", "name_sk": "Gastronomia", "icon": "utensils", "total_businesses": 24600, "trend": TrendDirection.VOLATILE},
    {"id": 8, "name": "Beauty Services", "name_sk": "Kozmetické služby", "icon": "scissors", "total_businesses": 22400, "trend": TrendDirection.STABLE},
    {"id": 9, "name": "Education & Coaching", "name_sk": "Vzdelávanie a koučing", "icon": "graduation-cap", "total_businesses": 18900, "trend": TrendDirection.STRONG_GROWTH},
    {"id": 10, "name": "Fitness & Wellness", "name_sk": "Fitness a wellness", "icon": "dumbbell", "total_businesses": 15200, "trend": TrendDirection.GROWTH},
]

SAMPLE_HUSTLE_TYPES = [
    # IT Services
    {"id": 1, "category_id": 5, "name": "Web Development", "name_sk": "Tvorba webstránok", "avg_hourly_rate": 35, "min_price": 200, "max_price": 5000, "typical_margin": 0.7, "startup_cost_score": 10, "requires_license": False, "requires_education": False, "requires_experience": True, "requires_equipment": True},
    {"id": 2, "category_id": 5, "name": "Mobile App Development", "name_sk": "Vývoj mobilných aplikácií", "avg_hourly_rate": 45, "min_price": 1000, "max_price": 20000, "typical_margin": 0.75, "startup_cost_score": 15, "requires_license": False, "requires_education": False, "requires_experience": True, "requires_equipment": True},
    {"id": 3, "category_id": 5, "name": "IT Consulting", "name_sk": "IT poradenstvo", "avg_hourly_rate": 50, "min_price": 100, "max_price": 500, "typical_margin": 0.85, "startup_cost_score": 5, "requires_license": False, "requires_education": False, "requires_experience": True, "requires_equipment": False},

    # Creative Services
    {"id": 4, "category_id": 6, "name": "Graphic Design", "name_sk": "Grafický dizajn", "avg_hourly_rate": 25, "min_price": 50, "max_price": 2000, "typical_margin": 0.65, "startup_cost_score": 15, "requires_license": False, "requires_education": False, "requires_experience": True, "requires_equipment": True},
    {"id": 5, "category_id": 6, "name": "Video Production", "name_sk": "Tvorba videa", "avg_hourly_rate": 40, "min_price": 200, "max_price": 5000, "typical_margin": 0.5, "startup_cost_score": 25, "requires_license": False, "requires_education": False, "requires_experience": True, "requires_equipment": True},
    {"id": 6, "category_id": 6, "name": "Photography", "name_sk": "Fotografovanie", "avg_hourly_rate": 30, "min_price": 100, "max_price": 1000, "typical_margin": 0.55, "startup_cost_score": 20, "requires_license": False, "requires_education": False, "requires_experience": True, "requires_equipment": True},

    # Education & Coaching
    {"id": 7, "category_id": 9, "name": "Online Tutoring", "name_sk": "Online doučovanie", "avg_hourly_rate": 20, "min_price": 15, "max_price": 50, "typical_margin": 0.9, "startup_cost_score": 5, "requires_license": False, "requires_education": True, "requires_experience": False, "requires_equipment": False},
    {"id": 8, "category_id": 9, "name": "Language Teaching", "name_sk": "Výučba jazykov", "avg_hourly_rate": 25, "min_price": 15, "max_price": 40, "typical_margin": 0.85, "startup_cost_score": 5, "requires_license": False, "requires_education": True, "requires_experience": False, "requires_equipment": False},
    {"id": 9, "category_id": 9, "name": "Business Coaching", "name_sk": "Biznis koučing", "avg_hourly_rate": 60, "min_price": 50, "max_price": 200, "typical_margin": 0.9, "startup_cost_score": 5, "requires_license": False, "requires_education": False, "requires_experience": True, "requires_equipment": False},

    # Fitness & Wellness
    {"id": 10, "category_id": 10, "name": "Personal Training", "name_sk": "Osobný tréning", "avg_hourly_rate": 30, "min_price": 20, "max_price": 60, "typical_margin": 0.7, "startup_cost_score": 10, "requires_license": True, "requires_education": True, "requires_experience": False, "requires_equipment": True},
    {"id": 11, "category_id": 10, "name": "Yoga Instruction", "name_sk": "Výučba jogy", "avg_hourly_rate": 25, "min_price": 10, "max_price": 30, "typical_margin": 0.75, "startup_cost_score": 10, "requires_license": True, "requires_education": True, "requires_experience": False, "requires_equipment": True},

    # Beauty Services
    {"id": 12, "category_id": 8, "name": "Hairdressing", "name_sk": "Kaderníctvo", "avg_hourly_rate": 20, "min_price": 15, "max_price": 100, "typical_margin": 0.5, "startup_cost_score": 20, "requires_license": True, "requires_education": True, "requires_experience": False, "requires_equipment": True},
    {"id": 13, "category_id": 8, "name": "Nail Art", "name_sk": "Manikúra/pedikúra", "avg_hourly_rate": 15, "min_price": 20, "max_price": 60, "typical_margin": 0.55, "startup_cost_score": 15, "requires_license": True, "requires_education": True, "requires_experience": False, "requires_equipment": True},
]


@router.get("/categories", response_model=List[HustleCategoryRead])
async def list_categories():
    """List all hustle categories with statistics."""
    return [
        HustleCategoryRead(
            id=c["id"],
            name=c["name"],
            name_sk=c["name_sk"],
            icon=c.get("icon"),
            total_businesses=c["total_businesses"],
            trend=c["trend"],
        )
        for c in SAMPLE_CATEGORIES
    ]


@router.get("/types", response_model=List[HustleTypeRead])
async def list_hustle_types(
    category_id: Optional[int] = Query(None, description="Filter by category"),
    search: Optional[str] = Query(None, description="Search in name"),
):
    """List hustle types with optional filtering."""
    results = SAMPLE_HUSTLE_TYPES.copy()

    if category_id:
        results = [h for h in results if h["category_id"] == category_id]

    if search:
        search_lower = search.lower()
        results = [
            h for h in results
            if search_lower in h["name"].lower() or search_lower in h["name_sk"].lower()
        ]

    return [
        HustleTypeRead(
            id=h["id"],
            category_id=h["category_id"],
            name=h["name"],
            name_sk=h["name_sk"],
            avg_hourly_rate=h.get("avg_hourly_rate"),
            min_price=h.get("min_price"),
            max_price=h.get("max_price"),
            entry_barrier_score=_calculate_barrier_score(h),
        )
        for h in results
    ]


@router.get("/types/{hustle_id}")
async def get_hustle_detail(hustle_id: int):
    """Get detailed hustle type information."""
    hustle = next((h for h in SAMPLE_HUSTLE_TYPES if h["id"] == hustle_id), None)

    if not hustle:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Hustle type not found")

    category = next((c for c in SAMPLE_CATEGORIES if c["id"] == hustle["category_id"]), None)

    return {
        **hustle,
        "entry_barrier_score": _calculate_barrier_score(hustle),
        "category": category,
        "startup_checklist": _get_startup_checklist(hustle),
    }


@router.get("/trending")
async def get_trending_hustles(limit: int = Query(5, ge=1, le=20)):
    """Get trending hustle types based on growth."""
    # Sort by category trend (strong_growth first)
    trend_order = {
        TrendDirection.STRONG_GROWTH: 0,
        TrendDirection.GROWTH: 1,
        TrendDirection.STABLE: 2,
        TrendDirection.VOLATILE: 3,
        TrendDirection.DECLINING: 4,
    }

    sorted_categories = sorted(
        SAMPLE_CATEGORIES,
        key=lambda c: trend_order.get(c["trend"], 5)
    )[:limit]

    return [
        {
            "category": c["name_sk"],
            "trend": c["trend"].value,
            "total_businesses": c["total_businesses"],
            "sample_hustles": [
                h["name_sk"]
                for h in SAMPLE_HUSTLE_TYPES
                if h["category_id"] == c["id"]
            ][:3],
        }
        for c in sorted_categories
    ]


def _calculate_barrier_score(hustle: dict) -> int:
    """Calculate entry barrier score."""
    score = hustle.get("startup_cost_score", 0)
    if hustle.get("requires_license"):
        score += 25
    if hustle.get("requires_education"):
        score += 20
    if hustle.get("requires_experience"):
        score += 15
    if hustle.get("requires_equipment"):
        score += 10
    return min(100, score)


def _get_startup_checklist(hustle: dict) -> List[dict]:
    """Generate startup checklist for hustle type."""
    checklist = [
        {"step": 1, "task": "Zaregistrovať živnosť", "task_sk": "Register trade license", "required": True},
        {"step": 2, "task": "Založiť bankový účet", "task_sk": "Open business bank account", "required": True},
        {"step": 3, "task": "Prihlásiť sa na zdravotné poistenie", "task_sk": "Register for health insurance", "required": True},
    ]

    if hustle.get("requires_license"):
        checklist.append({
            "step": len(checklist) + 1,
            "task": "Získať potrebné licencie/certifikáty",
            "task_sk": "Obtain required licenses/certificates",
            "required": True,
        })

    if hustle.get("requires_equipment"):
        checklist.append({
            "step": len(checklist) + 1,
            "task": "Zaobstarať vybavenie",
            "task_sk": "Acquire equipment",
            "required": True,
        })

    checklist.extend([
        {"step": len(checklist) + 1, "task": "Vytvoriť cenník", "task_sk": "Create price list", "required": False},
        {"step": len(checklist) + 1, "task": "Založiť webstránku/sociálne siete", "task_sk": "Set up website/social media", "required": False},
        {"step": len(checklist) + 1, "task": "Prvý zákazník!", "task_sk": "First customer!", "required": False},
    ])

    return checklist
