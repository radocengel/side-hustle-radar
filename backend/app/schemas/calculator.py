"""Profit calculator schemas with Slovak tax calculations."""

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class BusinessForm(str, Enum):
    """Type of business entity."""
    ZIVNOST = "zivnost"  # Živnosť (sole proprietorship)
    SRO = "sro"  # s.r.o. (limited liability company)


class ExpenseType(str, Enum):
    """Method of expense calculation."""
    PAUSAL = "pausal"  # Paušálne výdavky (flat 60%)
    SKUTOCNE = "skutocne"  # Skutočné výdavky (actual expenses)


class ProfitCalculation(BaseModel):
    """Input for profit calculation."""
    monthly_revenue: float = Field(gt=0, description="Predpokladaný mesačný obrat (EUR)")
    monthly_expenses: float = Field(ge=0, description="Mesačné náklady (materiál, doprava...)")
    business_form: BusinessForm = Field(default=BusinessForm.ZIVNOST)
    expense_type: ExpenseType = Field(default=ExpenseType.PAUSAL)

    # Optional details
    has_other_employment: bool = Field(default=True, description="Má iný hlavný príjem zo zamestnania")
    is_vat_payer: bool = Field(default=False, description="Je platiteľom DPH")

    # For comparison
    compare_with_employment: bool = Field(default=True)
    equivalent_gross_salary: Optional[float] = Field(default=None, description="Hrubá mzda pre porovnanie")


class TaxBreakdown(BaseModel):
    """Detailed tax breakdown."""
    # Revenue
    annual_revenue: float
    monthly_revenue: float

    # Expenses
    deductible_expenses: float
    expense_method: ExpenseType

    # Tax base
    tax_base: float
    nezdanitelna_cast: float  # Non-taxable amount (€5,646.24 for 2025)
    adjusted_tax_base: float

    # Income tax
    income_tax_rate: float
    income_tax: float

    # Health insurance (Zdravotné poistenie)
    health_insurance_base: float
    health_insurance_rate: float
    health_insurance: float
    health_insurance_monthly: float

    # Social insurance (Sociálne poistenie) - only if revenue > threshold
    social_insurance_base: float
    social_insurance_rate: float
    social_insurance: float
    social_insurance_monthly: float
    social_insurance_applies: bool

    # Totals
    total_tax_burden: float
    effective_tax_rate: float


class EmploymentComparison(BaseModel):
    """Comparison with employment income."""
    gross_salary: float
    net_salary: float
    employer_cost: float
    employee_tax_burden: float
    effective_rate: float


class ProfitResult(BaseModel):
    """Result of profit calculation."""
    # Summary
    annual_revenue: float
    annual_expenses: float
    annual_profit_gross: float
    annual_profit_net: float

    monthly_revenue: float
    monthly_expenses: float
    monthly_profit_gross: float
    monthly_profit_net: float

    # Tax details
    tax_breakdown: TaxBreakdown

    # Effective metrics
    effective_tax_rate: float
    hourly_rate_equivalent: float  # Assuming 160 hours/month

    # Minimum thresholds
    minimum_monthly_odvody: float  # Minimum social/health contributions
    break_even_revenue: float  # Revenue needed to cover minimum odvody

    # Comparison
    employment_comparison: Optional[EmploymentComparison] = None
    is_more_profitable_than_employment: Optional[bool] = None

    # Recommendations
    recommendations: list[str] = []
