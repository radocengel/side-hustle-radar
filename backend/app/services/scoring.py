"""
Opportunity Scoring Service

Implements the Opportunity Score algorithm from the business plan:

Opportunity Score = (w_demand × Demand + w_comp × (100-Competition) +
                    w_profit × Profitability + w_trend × Trend +
                    w_barriers × (100-Barriers)) × Confidence

Default weights:
- w_demand = 0.30 (Dopyt)
- w_competition = 0.25 (Konkurencia - invertovaná)
- w_profitability = 0.25 (Ziskovosť)
- w_trend = 0.15 (Trend 12m)
- w_barriers = 0.05 (Bariéry vstupu - invertované)
"""

from dataclasses import dataclass
from typing import Optional

from app.core.config import settings


@dataclass
class ScoreComponents:
    """Individual score components for opportunity calculation."""
    demand_index: float  # 0-100
    competition_index: float  # 0-100 (higher = more competition = worse)
    profitability_index: float  # 0-100
    trend_score: float  # 0-100
    barrier_score: float  # 0-100 (higher = more barriers = worse)
    confidence: float  # 0-1


@dataclass
class OpportunityScoreResult:
    """Result of opportunity score calculation."""
    total_score: float
    demand_contribution: float
    competition_contribution: float
    profitability_contribution: float
    trend_contribution: float
    barrier_contribution: float
    confidence: float
    interpretation: str


class OpportunityScoringService:
    """Service for calculating opportunity scores."""

    def __init__(
        self,
        weight_demand: float = None,
        weight_competition: float = None,
        weight_profitability: float = None,
        weight_trend: float = None,
        weight_barriers: float = None,
    ):
        """Initialize with custom weights or use defaults from settings."""
        self.w_demand = weight_demand or settings.WEIGHT_DEMAND
        self.w_competition = weight_competition or settings.WEIGHT_COMPETITION
        self.w_profitability = weight_profitability or settings.WEIGHT_PROFITABILITY
        self.w_trend = weight_trend or settings.WEIGHT_TREND
        self.w_barriers = weight_barriers or settings.WEIGHT_BARRIERS

    def calculate_score(self, components: ScoreComponents) -> OpportunityScoreResult:
        """
        Calculate the opportunity score based on all components.

        The formula inverts competition and barriers since lower is better for those.
        """
        # Invert competition and barriers (lower is better)
        adjusted_competition = 100 - components.competition_index
        adjusted_barriers = 100 - components.barrier_score

        # Calculate weighted contributions
        demand_contrib = self.w_demand * components.demand_index
        competition_contrib = self.w_competition * adjusted_competition
        profitability_contrib = self.w_profitability * components.profitability_index
        trend_contrib = self.w_trend * components.trend_score
        barrier_contrib = self.w_barriers * adjusted_barriers

        # Sum up raw score
        raw_score = (
            demand_contrib +
            competition_contrib +
            profitability_contrib +
            trend_contrib +
            barrier_contrib
        )

        # Apply confidence multiplier
        final_score = raw_score * components.confidence

        # Ensure score is within bounds
        final_score = max(0, min(100, final_score))

        return OpportunityScoreResult(
            total_score=round(final_score, 1),
            demand_contribution=round(demand_contrib, 2),
            competition_contribution=round(competition_contrib, 2),
            profitability_contribution=round(profitability_contrib, 2),
            trend_contribution=round(trend_contrib, 2),
            barrier_contribution=round(barrier_contrib, 2),
            confidence=components.confidence,
            interpretation=self._interpret_score(final_score),
        )

    def calculate_demand_index(
        self,
        demand_count_30d: int,
        national_avg_demand: float = 50.0,
    ) -> float:
        """
        Calculate Demand Index (0-100).

        Počet dopytov/inzerátov za posledných 30 dní normalizovaný voči
        národnému priemeru. 2x priemer = 100 bodov.
        """
        if national_avg_demand <= 0:
            return 50.0

        ratio = demand_count_30d / national_avg_demand
        # 2x average = 100 points, cap at 100
        index = min(100, ratio * 50)
        return round(index, 1)

    def calculate_competition_index(
        self,
        providers_per_10k: float,
        benchmark_per_10k: float = 5.0,
    ) -> float:
        """
        Calculate Competition Index (0-100).

        Hustota poskytovateľov na 10,000 obyvateľov voči benchmarku.
        Vyššie = viac konkurencie = horšie (preto invertujeme pri výpočte skóre).
        """
        if benchmark_per_10k <= 0:
            return 50.0

        ratio = providers_per_10k / benchmark_per_10k
        # 2x benchmark = 100 points (saturated market)
        index = min(100, ratio * 50)
        return round(index, 1)

    def calculate_profitability_index(
        self,
        estimated_margin: float,  # 0-1
        category_avg_margin: float = 0.4,
        regional_price_factor: float = 1.0,  # >1 if prices above national avg
    ) -> float:
        """
        Calculate Profitability Index (0-100).

        Hrubá marža porovnaná s benchmarkom kategórie.
        Bonus za nadpriemerné regionálne ceny.
        """
        if category_avg_margin <= 0:
            base_score = estimated_margin * 100
        else:
            # Compare to category average
            ratio = estimated_margin / category_avg_margin
            base_score = min(80, ratio * 50)  # Cap base at 80

        # Bonus for higher regional prices (up to 20 extra points)
        regional_bonus = min(20, (regional_price_factor - 1) * 40)

        index = min(100, base_score + regional_bonus)
        return round(index, 1)

    def calculate_trend_score(
        self,
        demand_trend_12m: float,  # Percentage change (-100 to +100+)
        supply_trend_12m: float = 0.0,  # Percentage change in providers
    ) -> float:
        """
        Calculate Trend Score (0-100).

        12-mesačný trend dopytu:
        - +20% = 80 bodov
        - +10% = 70 bodov
        - stabilný = 60 bodov

        Penalizácia ak ponuka rastie rýchlejšie ako dopyt.
        """
        # Base score from demand trend
        if demand_trend_12m >= 20:
            base_score = 80 + min(20, (demand_trend_12m - 20) / 2)  # Up to 100
        elif demand_trend_12m >= 10:
            base_score = 70 + (demand_trend_12m - 10)  # 70-80
        elif demand_trend_12m >= 0:
            base_score = 60 + demand_trend_12m  # 60-70
        elif demand_trend_12m >= -10:
            base_score = 50 + demand_trend_12m  # 40-60
        else:
            base_score = max(20, 40 + demand_trend_12m / 2)  # 20-40

        # Penalty if supply growing faster than demand
        supply_demand_gap = supply_trend_12m - demand_trend_12m
        if supply_demand_gap > 0:
            penalty = min(20, supply_demand_gap / 2)
            base_score -= penalty

        return round(max(0, min(100, base_score)), 1)

    def calculate_entry_barriers(
        self,
        startup_cost_score: int,  # 0-30
        requires_license: bool,
        requires_education: bool,
        requires_experience: bool,
        requires_equipment: bool,
    ) -> float:
        """
        Calculate Entry Barriers score (0-100).

        Body za:
        - štartovacie náklady (0-30)
        - licencie (+25)
        - vzdelanie (+20)
        - prax (+15)
        - vybavenie (+10)
        """
        score = startup_cost_score
        if requires_license:
            score += 25
        if requires_education:
            score += 20
        if requires_experience:
            score += 15
        if requires_equipment:
            score += 10

        return min(100, score)

    def calculate_confidence(
        self,
        data_points: int,
        data_freshness_days: int,
        source_quality: float = 0.8,  # 0-1
    ) -> float:
        """
        Calculate confidence level (0-1) based on data quality.
        """
        # More data points = higher confidence
        data_confidence = min(1.0, data_points / 100)

        # Fresher data = higher confidence
        freshness_confidence = max(0.5, 1.0 - (data_freshness_days / 90))

        # Combine factors
        confidence = (
            data_confidence * 0.4 +
            freshness_confidence * 0.3 +
            source_quality * 0.3
        )

        return round(confidence, 2)

    def _interpret_score(self, score: float) -> str:
        """Provide human-readable interpretation of score."""
        if score >= 80:
            return "Výborná príležitosť - vysoký dopyt, nízka konkurencia"
        elif score >= 65:
            return "Dobrá príležitosť - priaznivé podmienky na trhu"
        elif score >= 50:
            return "Priemerná príležitosť - zvážte diferenciáciu"
        elif score >= 35:
            return "Slabšia príležitosť - vysoká konkurencia alebo nízky dopyt"
        else:
            return "Náročná príležitosť - odporúčame hľadať alternatívy"


# Convenience function for quick calculations
def calculate_opportunity_score(
    demand_count_30d: int,
    providers_per_10k: float,
    estimated_margin: float,
    demand_trend_12m: float,
    startup_cost_score: int,
    requires_license: bool = False,
    requires_education: bool = False,
    requires_experience: bool = False,
    requires_equipment: bool = False,
    data_points: int = 50,
    data_freshness_days: int = 7,
) -> OpportunityScoreResult:
    """Calculate opportunity score with default parameters."""
    service = OpportunityScoringService()

    components = ScoreComponents(
        demand_index=service.calculate_demand_index(demand_count_30d),
        competition_index=service.calculate_competition_index(providers_per_10k),
        profitability_index=service.calculate_profitability_index(estimated_margin),
        trend_score=service.calculate_trend_score(demand_trend_12m),
        barrier_score=service.calculate_entry_barriers(
            startup_cost_score,
            requires_license,
            requires_education,
            requires_experience,
            requires_equipment,
        ),
        confidence=service.calculate_confidence(data_points, data_freshness_days),
    )

    return service.calculate_score(components)
