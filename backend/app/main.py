"""
Side Hustle Radar - Backend API

A data-driven platform helping Slovaks find profitable side hustle opportunities.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api import opportunities, calculator, grants, hustles, regions


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    # Startup
    print(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    yield
    # Shutdown
    print("Shutting down...")


app = FastAPI(
    title=settings.APP_NAME,
    description="""
    ## Side Hustle Radar API

    Inteligentná platforma pre objavovanie a monetizáciu vedľajšieho príjmu na Slovensku.

    ### Features

    * **Opportunity Radar** - Find the best side hustle opportunities in your region
    * **Profit Calculator** - Calculate net profit with Slovak tax rules
    * **Grant Matcher** - Match with available grants and funding
    * **Startup Guide** - Step-by-step guide to starting your business

    ### API Endpoints

    * `/opportunities` - Search and filter side hustle opportunities
    * `/calculator` - Calculate profit and compare scenarios
    * `/grants` - Find matching grants and funding
    * `/hustles` - Browse hustle types and categories
    * `/regions` - Slovak regions and statistics
    """,
    version=settings.APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "https://sidehustleradar.sk",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(opportunities.router, prefix="/api/v1")
app.include_router(calculator.router, prefix="/api/v1")
app.include_router(grants.router, prefix="/api/v1")
app.include_router(hustles.router, prefix="/api/v1")
app.include_router(regions.router, prefix="/api/v1")


@app.get("/")
async def root():
    """Root endpoint with API info."""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": "Data-driven platform for side hustle discovery in Slovakia",
        "docs": "/docs",
        "endpoints": {
            "opportunities": "/api/v1/opportunities",
            "calculator": "/api/v1/calculator",
            "grants": "/api/v1/grants",
            "hustles": "/api/v1/hustles",
            "regions": "/api/v1/regions",
        },
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "version": settings.APP_VERSION,
    }


@app.get("/api/v1/stats")
async def get_platform_stats():
    """Get platform-wide statistics."""
    return {
        "total_hustle_types": 50,
        "total_regions": 8,
        "total_grants_available": 4,
        "active_users": 250,
        "market_data": {
            "total_businesses_sk": 377324,
            "new_businesses_yearly": 70000,
            "avg_startup_success_rate": 0.65,
        },
        "top_trending_categories": [
            {"name": "IT služby", "trend": "+15%"},
            {"name": "Vzdelávanie a koučing", "trend": "+12%"},
            {"name": "Kreatívne služby", "trend": "+8%"},
        ],
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
    )
