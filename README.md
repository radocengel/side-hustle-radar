# Side Hustle Radar

Data-driven platforma pre objavovanie a monetizáciu vedľajšieho príjmu na Slovensku.

## Overview

Side Hustle Radar je inteligentná platforma, ktorá pomáha Slovákom nájsť najziskovejšie príležitosti pre vedľajší príjem v ich regióne, založené na reálnych dátach z trhu.

### Key Features

- **Opportunity Radar** - Interaktívna mapa Slovenska s heat mapou príležitostí
- **Profit Kalkulačka** - Realistický výpočet čistého zisku po daniach a odvodoch
- **Grant Matcher** - Automatický matching na dostupné granty a dotácie
- **Startup Guide** - Krok-po-kroku návod na založenie živnosti

## Tech Stack

### Frontend
- Next.js 14 (App Router)
- React 18
- TypeScript
- Tailwind CSS
- React Query (TanStack Query)
- Zustand (State Management)

### Backend
- Python FastAPI
- SQLAlchemy 2.0 (Async)
- PostgreSQL + PostGIS
- Redis (Caching)
- Celery (Background Tasks)

## Project Structure

```
side-hustle-radar/
├── frontend/                 # Next.js frontend application
│   ├── src/
│   │   ├── app/             # Next.js App Router pages
│   │   ├── components/      # React components
│   │   ├── lib/            # Utilities and API client
│   │   └── types/          # TypeScript types
│   └── public/             # Static assets
│
├── backend/                 # FastAPI backend application
│   └── app/
│       ├── api/            # API route handlers
│       ├── core/           # Configuration and security
│       ├── db/             # Database connection
│       ├── models/         # SQLAlchemy models
│       ├── schemas/        # Pydantic schemas
│       ├── services/       # Business logic
│       └── scrapers/       # Data scrapers
│
└── README.md
```

## Getting Started

### Prerequisites

- Node.js 18+
- Python 3.11+
- PostgreSQL 16+
- Redis 7+

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
cp .env.example .env

# Run the server
uvicorn app.main:app --reload
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

## API Documentation

Once the backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Main Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/v1/opportunities` | List opportunities with filtering |
| `GET /api/v1/opportunities/heatmap` | Get heatmap data for map |
| `POST /api/v1/calculator/profit` | Calculate net profit |
| `GET /api/v1/grants/match` | Match grants to user profile |
| `GET /api/v1/hustles/types` | List hustle types |
| `GET /api/v1/regions` | List Slovak regions |

## Opportunity Scoring Algorithm

The opportunity score is calculated using the formula:

```
Score = (w_demand × Demand + w_comp × (100-Competition) +
         w_profit × Profitability + w_trend × Trend +
         w_barriers × (100-Barriers)) × Confidence
```

Default weights:
- Demand: 30%
- Competition: 25% (inverted)
- Profitability: 25%
- Trend: 15%
- Entry Barriers: 5% (inverted)

## Slovak Tax Calculator (2025)

The profit calculator includes:
- Income tax (15% / 19% / 25%)
- Health insurance (15%, min €97.80/month)
- Social insurance (33.15%, if applicable)
- Paušálne výdavky (60% flat deduction)
- Nezdaniteľná časť (€5,646.24/year)

## Data Sources

- RPO (Slovensko.digital) - Business registry
- ZRSR.sk - Trade license registry
- RÚZ - Financial statements
- ŠÚ SR - Statistics
- 123dopyt.sk - Service demand (scraped)

## Subscription Tiers

| Tier | Price | Features |
|------|-------|----------|
| FREE | €0 | 3 checks/month, basic calculator |
| STARTER | €9.90/month | Unlimited radar, full calculator, grant matcher |
| PRO | €24.90/month | + Trend analysis, API access, PDF export |
| BUSINESS | €99/month | White-label, unlimited API |

## Development Roadmap

### MVP (6 months)
- [x] Data foundation & API integrations
- [x] Core features (Radar, Calculator, Grant Matcher)
- [x] User authentication
- [ ] Premium features & billing
- [ ] Beta launch

### Post-MVP
- Mobile app
- Advanced analytics
- B2B partnerships
- Regional expansion

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is proprietary software. All rights reserved.

## Contact

- Website: https://sidehustleradar.sk
- Email: info@sidehustleradar.sk

---

Made with ❤️ in Slovakia
