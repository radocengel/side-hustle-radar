"""
Grant Matcher Service

Matches users with available grants and funding opportunities based on:
- Region eligibility
- Business type/category
- Employment status
- Business age
- Other requirements
"""

from typing import List, Optional
from dataclasses import dataclass

from app.schemas.grant import GrantMatchCriteria, GrantMatch, GrantRead


@dataclass
class MatchResult:
    """Result of grant matching."""
    score: float  # 0-100
    eligible: bool
    missing_requirements: List[str]
    notes: Optional[str] = None


class GrantMatcherService:
    """Service for matching grants to user profiles."""

    def match_grant(
        self,
        grant: dict,  # Grant data as dict
        criteria: GrantMatchCriteria,
    ) -> MatchResult:
        """
        Match a single grant against user criteria.

        Returns match score and eligibility status.
        """
        score = 100.0
        missing = []
        notes = []
        eligible = True

        # Check region eligibility
        if grant.get("eligible_regions"):
            if criteria.region_code and criteria.region_code not in grant["eligible_regions"]:
                score -= 50
                missing.append(f"Grant nie je dostupný vo vašom regióne ({criteria.region_code})")
                eligible = False

        # Check hustle type eligibility
        if grant.get("eligible_hustle_types"):
            if criteria.hustle_type_id and criteria.hustle_type_id not in grant["eligible_hustle_types"]:
                score -= 30
                missing.append("Váš typ podnikania nie je oprávnený")
                eligible = False

        # Check unemployment requirement
        if grant.get("min_unemployment_months"):
            if not criteria.is_unemployed:
                score -= 40
                missing.append("Grant vyžaduje evidenciu na úrade práce")
                eligible = False
            elif criteria.unemployment_months < grant["min_unemployment_months"]:
                score -= 20
                missing.append(
                    f"Potrebujete byť nezamestnaný min. {grant['min_unemployment_months']} mesiacov "
                    f"(máte {criteria.unemployment_months})"
                )
                eligible = False
            else:
                notes.append("Spĺňate podmienku evidencie na úrade práce")

        # Check business age requirement
        if grant.get("max_business_age_months") is not None:
            if criteria.has_existing_business:
                if criteria.business_age_months > grant["max_business_age_months"]:
                    score -= 40
                    missing.append(
                        f"Vaše podnikanie je staršie ako {grant['max_business_age_months']} mesiacov"
                    )
                    eligible = False

        # Bonus for matching requirements
        if grant.get("requires_business_plan") and eligible:
            notes.append("Budete potrebovať podnikateľský plán")

        # Normalize score
        score = max(0, min(100, score))

        return MatchResult(
            score=round(score, 1),
            eligible=eligible,
            missing_requirements=missing,
            notes="; ".join(notes) if notes else None,
        )

    def match_all_grants(
        self,
        grants: List[dict],
        criteria: GrantMatchCriteria,
        min_score: float = 0,
        only_eligible: bool = False,
    ) -> List[GrantMatch]:
        """
        Match all grants against user criteria.

        Returns sorted list of matches (best first).
        """
        matches = []

        for grant in grants:
            result = self.match_grant(grant, criteria)

            # Filter by criteria
            if result.score < min_score:
                continue
            if only_eligible and not result.eligible:
                continue

            matches.append(GrantMatch(
                grant=GrantRead(
                    id=grant["id"],
                    name=grant["name"],
                    name_sk=grant["name_sk"],
                    grant_type=grant["grant_type"],
                    status=grant["status"],
                    min_amount=grant.get("min_amount"),
                    max_amount=grant.get("max_amount"),
                    application_deadline=grant.get("application_deadline"),
                    provider=grant.get("provider"),
                ),
                match_score=result.score,
                eligible=result.eligible,
                missing_requirements=result.missing_requirements,
                notes=result.notes,
            ))

        # Sort by score (highest first), then by eligibility
        matches.sort(key=lambda m: (m.eligible, m.match_score), reverse=True)

        return matches

    def get_recommended_grants(
        self,
        grants: List[dict],
        criteria: GrantMatchCriteria,
        limit: int = 5,
    ) -> List[GrantMatch]:
        """Get top recommended grants for user."""
        all_matches = self.match_all_grants(
            grants,
            criteria,
            min_score=30,
            only_eligible=False,
        )
        return all_matches[:limit]


# Sample grants data for development/testing
SAMPLE_GRANTS = [
    {
        "id": 1,
        "name": "ÚPSVaR Contribution for Self-Employment",
        "name_sk": "Príspevok na samostatnú zárobkovú činnosť",
        "grant_type": "upsvr",
        "status": "open",
        "min_amount": 5500,
        "max_amount": 7592,
        "provider": "ÚPSVaR",
        "min_unemployment_months": 3,
        "requires_business_plan": True,
        "eligible_regions": None,  # All regions
        "max_business_age_months": 0,  # Must be starting new business
    },
    {
        "id": 2,
        "name": "SBA Microloan",
        "name_sk": "SBA Mikropôžička",
        "grant_type": "sba",
        "status": "open",
        "min_amount": 2500,
        "max_amount": 50000,
        "provider": "Slovak Business Agency",
        "min_unemployment_months": None,
        "requires_business_plan": True,
        "eligible_regions": None,
        "max_business_age_months": None,
    },
    {
        "id": 3,
        "name": "Program Slovakia - Support for SMEs",
        "name_sk": "Program Slovensko - Podpora MSP",
        "grant_type": "eu_funds",
        "status": "open",
        "min_amount": 10000,
        "max_amount": 200000,
        "provider": "MIRRI SR",
        "min_unemployment_months": None,
        "requires_business_plan": True,
        "eligible_regions": ["KE", "PO", "BB", "ZA", "NR", "TN", "TT"],  # Except BA
        "max_business_age_months": 36,
    },
    {
        "id": 4,
        "name": "Recovery Plan - Digitalization",
        "name_sk": "Plán obnovy - Digitalizácia",
        "grant_type": "recovery_plan",
        "status": "open",
        "min_amount": 5000,
        "max_amount": 100000,
        "provider": "Ministerstvo investícií",
        "min_unemployment_months": None,
        "requires_business_plan": True,
        "eligible_regions": None,
        "max_business_age_months": None,
        "eligible_hustle_types": [5, 6],  # IT services, Creative services
    },
]
