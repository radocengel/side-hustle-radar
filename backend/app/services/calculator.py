"""
Profit Calculator Service

Calculates net profit for Slovak side hustles considering:
- Income tax (15% or 19%/25%)
- Health insurance (Zdravotné poistenie) - 15% minimum €97.80/month (2025)
- Social insurance (Sociálne poistenie) - 33.15% if revenue > threshold
- Paušálne výdavky (60% flat deduction) vs actual expenses
- Non-taxable amount (Nezdaniteľná časť základu dane)

2025 Slovak Tax Parameters:
- Minimum health insurance: €97.80/month
- Minimum social insurance: €216.13/month (for those who qualify)
- Combined minimum odvody: ~€344/month
- Non-taxable base: €5,646.24/year
- Income tax: 15% up to €49,790, then 19%/25%
"""

from typing import Optional, List
from dataclasses import dataclass

from app.schemas.calculator import (
    ProfitCalculation,
    ProfitResult,
    TaxBreakdown,
    EmploymentComparison,
    BusinessForm,
    ExpenseType,
)


# 2025 Slovak tax constants
class SlovakTaxConstants2025:
    """Slovak tax constants for 2025."""

    # Non-taxable amount (Nezdaniteľná časť základu dane)
    NEZDANITELNA_CAST = 5646.24  # €/year (21× životné minimum)

    # Income tax rates
    TAX_RATE_15 = 0.15  # Up to €49,790
    TAX_RATE_19 = 0.19  # €49,790 - €176,800
    TAX_RATE_25 = 0.25  # Above €176,800
    TAX_THRESHOLD_15 = 49790
    TAX_THRESHOLD_25 = 176800

    # Health insurance (Zdravotné poistenie)
    HEALTH_INSURANCE_RATE = 0.15  # 15% for SZČO
    HEALTH_INSURANCE_MIN_MONTHLY = 97.80  # Minimum monthly
    HEALTH_INSURANCE_MIN_BASE = 652.00  # Minimum assessment base

    # Social insurance (Sociálne poistenie)
    SOCIAL_INSURANCE_RATE = 0.3315  # 33.15% for SZČO
    SOCIAL_INSURANCE_MIN_MONTHLY = 216.13  # Minimum monthly
    SOCIAL_INSURANCE_THRESHOLD = 7824  # Annual revenue threshold to pay SI

    # Paušálne výdavky (flat-rate expenses)
    PAUSAL_RATE = 0.60  # 60% of revenue
    PAUSAL_MAX = 20000  # Maximum €20,000/year

    # Minimum wage for comparisons
    MIN_WAGE_MONTHLY = 816  # €/month gross (2025)

    # Combined minimum odvody
    MIN_ODVODY_MONTHLY = 344  # Health + Social minimum


class ProfitCalculatorService:
    """Service for calculating side hustle profits in Slovakia."""

    def __init__(self, constants: SlovakTaxConstants2025 = None):
        self.c = constants or SlovakTaxConstants2025()

    def calculate(self, input: ProfitCalculation) -> ProfitResult:
        """Calculate net profit from side hustle."""

        # Annualize
        annual_revenue = input.monthly_revenue * 12
        annual_expenses_actual = input.monthly_expenses * 12

        # Determine deductible expenses
        if input.expense_type == ExpenseType.PAUSAL:
            pausal_expenses = min(
                annual_revenue * self.c.PAUSAL_RATE,
                self.c.PAUSAL_MAX
            )
            deductible_expenses = pausal_expenses
        else:
            deductible_expenses = annual_expenses_actual

        # Calculate tax base
        tax_base = annual_revenue - deductible_expenses

        # Apply non-taxable amount (only for živnosť, not s.r.o.)
        if input.business_form == BusinessForm.ZIVNOST:
            nezdanitelna = self.c.NEZDANITELNA_CAST
            adjusted_tax_base = max(0, tax_base - nezdanitelna)
        else:
            nezdanitelna = 0
            adjusted_tax_base = tax_base

        # Calculate income tax
        income_tax, tax_rate = self._calculate_income_tax(adjusted_tax_base)

        # Calculate health insurance
        health_base = max(tax_base / 2, self.c.HEALTH_INSURANCE_MIN_BASE * 12)
        health_insurance = max(
            health_base * self.c.HEALTH_INSURANCE_RATE,
            self.c.HEALTH_INSURANCE_MIN_MONTHLY * 12
        )

        # Calculate social insurance (only if revenue above threshold)
        social_applies = annual_revenue > self.c.SOCIAL_INSURANCE_THRESHOLD
        if social_applies:
            social_base = tax_base / 2
            social_insurance = max(
                social_base * self.c.SOCIAL_INSURANCE_RATE,
                self.c.SOCIAL_INSURANCE_MIN_MONTHLY * 12
            )
        else:
            social_base = 0
            social_insurance = 0

        # Total tax burden
        total_tax_burden = income_tax + health_insurance + social_insurance

        # Net profit
        annual_profit_gross = tax_base
        annual_profit_net = annual_revenue - annual_expenses_actual - total_tax_burden

        # Effective tax rate
        if annual_revenue > 0:
            effective_rate = total_tax_burden / annual_revenue
        else:
            effective_rate = 0

        # Tax breakdown
        tax_breakdown = TaxBreakdown(
            annual_revenue=annual_revenue,
            monthly_revenue=input.monthly_revenue,
            deductible_expenses=deductible_expenses,
            expense_method=input.expense_type,
            tax_base=tax_base,
            nezdanitelna_cast=nezdanitelna,
            adjusted_tax_base=adjusted_tax_base,
            income_tax_rate=tax_rate,
            income_tax=round(income_tax, 2),
            health_insurance_base=health_base,
            health_insurance_rate=self.c.HEALTH_INSURANCE_RATE,
            health_insurance=round(health_insurance, 2),
            health_insurance_monthly=round(health_insurance / 12, 2),
            social_insurance_base=social_base,
            social_insurance_rate=self.c.SOCIAL_INSURANCE_RATE if social_applies else 0,
            social_insurance=round(social_insurance, 2),
            social_insurance_monthly=round(social_insurance / 12, 2),
            social_insurance_applies=social_applies,
            total_tax_burden=round(total_tax_burden, 2),
            effective_tax_rate=round(effective_rate, 4),
        )

        # Employment comparison
        employment_comparison = None
        is_more_profitable = None
        if input.compare_with_employment and input.equivalent_gross_salary:
            employment_comparison = self._calculate_employment(
                input.equivalent_gross_salary
            )
            is_more_profitable = (
                annual_profit_net / 12 > employment_comparison.net_salary
            )

        # Recommendations
        recommendations = self._generate_recommendations(
            input, annual_revenue, annual_profit_net, tax_breakdown
        )

        # Break-even calculation
        break_even = self._calculate_break_even()

        return ProfitResult(
            annual_revenue=round(annual_revenue, 2),
            annual_expenses=round(annual_expenses_actual, 2),
            annual_profit_gross=round(annual_profit_gross, 2),
            annual_profit_net=round(annual_profit_net, 2),
            monthly_revenue=round(input.monthly_revenue, 2),
            monthly_expenses=round(input.monthly_expenses, 2),
            monthly_profit_gross=round(annual_profit_gross / 12, 2),
            monthly_profit_net=round(annual_profit_net / 12, 2),
            tax_breakdown=tax_breakdown,
            effective_tax_rate=round(effective_rate * 100, 1),
            hourly_rate_equivalent=round(annual_profit_net / 12 / 160, 2),
            minimum_monthly_odvody=self.c.MIN_ODVODY_MONTHLY,
            break_even_revenue=break_even,
            employment_comparison=employment_comparison,
            is_more_profitable_than_employment=is_more_profitable,
            recommendations=recommendations,
        )

    def _calculate_income_tax(self, tax_base: float) -> tuple[float, float]:
        """Calculate income tax based on progressive rates."""
        if tax_base <= 0:
            return 0, 0

        if tax_base <= self.c.TAX_THRESHOLD_15:
            return tax_base * self.c.TAX_RATE_15, self.c.TAX_RATE_15
        elif tax_base <= self.c.TAX_THRESHOLD_25:
            tax = (
                self.c.TAX_THRESHOLD_15 * self.c.TAX_RATE_15 +
                (tax_base - self.c.TAX_THRESHOLD_15) * self.c.TAX_RATE_19
            )
            return tax, self.c.TAX_RATE_19
        else:
            tax = (
                self.c.TAX_THRESHOLD_15 * self.c.TAX_RATE_15 +
                (self.c.TAX_THRESHOLD_25 - self.c.TAX_THRESHOLD_15) * self.c.TAX_RATE_19 +
                (tax_base - self.c.TAX_THRESHOLD_25) * self.c.TAX_RATE_25
            )
            return tax, self.c.TAX_RATE_25

    def _calculate_employment(self, gross_salary: float) -> EmploymentComparison:
        """Calculate net salary for employment comparison."""
        annual_gross = gross_salary * 12

        # Employee contributions
        employee_health = annual_gross * 0.04  # 4%
        employee_social = annual_gross * 0.094  # 9.4%
        employee_contributions = employee_health + employee_social

        # Tax base
        tax_base = annual_gross - employee_contributions - self.c.NEZDANITELNA_CAST

        # Income tax
        income_tax, _ = self._calculate_income_tax(max(0, tax_base))

        # Net salary
        net_annual = annual_gross - employee_contributions - income_tax

        # Employer cost
        employer_health = annual_gross * 0.10  # 10%
        employer_social = annual_gross * 0.252  # 25.2%
        employer_cost = annual_gross + employer_health + employer_social

        return EmploymentComparison(
            gross_salary=gross_salary,
            net_salary=round(net_annual / 12, 2),
            employer_cost=round(employer_cost / 12, 2),
            employee_tax_burden=round(
                (employee_contributions + income_tax) / 12, 2
            ),
            effective_rate=round(
                (employee_contributions + income_tax) / annual_gross * 100, 1
            ),
        )

    def _calculate_break_even(self) -> float:
        """Calculate minimum revenue to cover minimum odvody."""
        # Simplified: revenue needed to pay minimum contributions
        min_annual_odvody = self.c.MIN_ODVODY_MONTHLY * 12
        # Assuming 60% paušál, need revenue where (40% of revenue) covers odvody
        return round(min_annual_odvody / 0.4 / 12, 2)

    def _generate_recommendations(
        self,
        input: ProfitCalculation,
        annual_revenue: float,
        annual_profit_net: float,
        tax_breakdown: TaxBreakdown,
    ) -> List[str]:
        """Generate personalized recommendations."""
        recommendations = []

        # Check if paušál vs actual is better
        if input.expense_type == ExpenseType.PAUSAL:
            actual_rate = input.monthly_expenses / input.monthly_revenue if input.monthly_revenue > 0 else 0
            if actual_rate > 0.6:
                recommendations.append(
                    "Vaše skutočné výdavky ({}%) presahujú paušál (60%). "
                    "Zvážte vedenie účtovníctva pre vyššie odpočty.".format(
                        round(actual_rate * 100)
                    )
                )

        # VAT threshold warning
        if annual_revenue > 45000:
            recommendations.append(
                "Pri obrate nad €49,790/rok sa stanete povinným platiteľom DPH. "
                "Zvážte dobrovoľnú registráciu ak máte B2B zákazníkov."
            )

        # Minimum odvody warning
        if annual_profit_net < self.c.MIN_ODVODY_MONTHLY * 12:
            recommendations.append(
                "Váš čistý zisk nepokrýva minimálne odvody (€{}/mes). "
                "Zvýšte obrat alebo znížte náklady.".format(
                    self.c.MIN_ODVODY_MONTHLY
                )
            )

        # Social insurance threshold
        if annual_revenue < self.c.SOCIAL_INSURANCE_THRESHOLD * 1.2:
            recommendations.append(
                "Váš obrat je blízko hranice pre sociálne poistenie (€{}/rok). "
                "Pri prekročení platíte odvody ~€{}/mes navyše.".format(
                    self.c.SOCIAL_INSURANCE_THRESHOLD,
                    round(self.c.SOCIAL_INSURANCE_MIN_MONTHLY)
                )
            )

        # High effective tax rate
        if tax_breakdown.effective_tax_rate > 0.4:
            recommendations.append(
                "Vaša efektívna daňová sadzba ({}%) je vysoká. "
                "Zvážte optimalizáciu nákladov alebo zmenu právnej formy.".format(
                    round(tax_breakdown.effective_tax_rate * 100)
                )
            )

        return recommendations


# Convenience function
def calculate_profit(
    monthly_revenue: float,
    monthly_expenses: float = 0,
    business_form: str = "zivnost",
    expense_type: str = "pausal",
    equivalent_salary: float = None,
) -> ProfitResult:
    """Quick profit calculation with defaults."""
    service = ProfitCalculatorService()

    calculation = ProfitCalculation(
        monthly_revenue=monthly_revenue,
        monthly_expenses=monthly_expenses,
        business_form=BusinessForm(business_form),
        expense_type=ExpenseType(expense_type),
        compare_with_employment=equivalent_salary is not None,
        equivalent_gross_salary=equivalent_salary,
    )

    return service.calculate(calculation)
