"""Profit Calculator API endpoints."""

from fastapi import APIRouter

from app.schemas.calculator import (
    ProfitCalculation,
    ProfitResult,
    BusinessForm,
    ExpenseType,
)
from app.services.calculator import ProfitCalculatorService

router = APIRouter(prefix="/calculator", tags=["calculator"])


@router.post("/profit", response_model=ProfitResult)
async def calculate_profit(calculation: ProfitCalculation):
    """
    Calculate net profit for a side hustle.

    Takes into account:
    - Slovak income tax rates (15%/19%/25%)
    - Health insurance (15%, min €97.80/month)
    - Social insurance (33.15% if applicable)
    - Paušálne výdavky (60%) or actual expenses
    - Non-taxable amount (€5,646.24)
    """
    service = ProfitCalculatorService()
    return service.calculate(calculation)


@router.get("/quick")
async def quick_calculate(
    monthly_revenue: float,
    monthly_expenses: float = 0,
    business_form: str = "zivnost",
    expense_type: str = "pausal",
    compare_salary: float = None,
):
    """
    Quick profit calculation with query parameters.

    Example: /calculator/quick?monthly_revenue=2000&monthly_expenses=500
    """
    service = ProfitCalculatorService()

    calculation = ProfitCalculation(
        monthly_revenue=monthly_revenue,
        monthly_expenses=monthly_expenses,
        business_form=BusinessForm(business_form),
        expense_type=ExpenseType(expense_type),
        compare_with_employment=compare_salary is not None,
        equivalent_gross_salary=compare_salary,
    )

    result = service.calculate(calculation)

    # Return simplified response
    return {
        "monthly_revenue": result.monthly_revenue,
        "monthly_profit_net": result.monthly_profit_net,
        "effective_tax_rate": f"{result.effective_tax_rate}%",
        "hourly_rate": f"€{result.hourly_rate_equivalent}/hod",
        "minimum_odvody": f"€{result.minimum_monthly_odvody}/mes",
        "tax_breakdown": {
            "income_tax": result.tax_breakdown.income_tax,
            "health_insurance": result.tax_breakdown.health_insurance,
            "social_insurance": result.tax_breakdown.social_insurance,
        },
        "recommendations": result.recommendations,
    }


@router.get("/thresholds")
async def get_tax_thresholds():
    """
    Get current Slovak tax thresholds and rates.

    Useful for displaying tax brackets in the UI.
    """
    from app.services.calculator import SlovakTaxConstants2025

    c = SlovakTaxConstants2025()

    return {
        "year": 2025,
        "income_tax": {
            "rate_15_percent_up_to": c.TAX_THRESHOLD_15,
            "rate_19_percent_up_to": c.TAX_THRESHOLD_25,
            "rate_25_percent_above": c.TAX_THRESHOLD_25,
        },
        "health_insurance": {
            "rate": f"{c.HEALTH_INSURANCE_RATE * 100}%",
            "minimum_monthly": c.HEALTH_INSURANCE_MIN_MONTHLY,
        },
        "social_insurance": {
            "rate": f"{c.SOCIAL_INSURANCE_RATE * 100}%",
            "minimum_monthly": c.SOCIAL_INSURANCE_MIN_MONTHLY,
            "revenue_threshold": c.SOCIAL_INSURANCE_THRESHOLD,
        },
        "pausal_expenses": {
            "rate": f"{c.PAUSAL_RATE * 100}%",
            "maximum": c.PAUSAL_MAX,
        },
        "non_taxable_amount": c.NEZDANITELNA_CAST,
        "minimum_wage": c.MIN_WAGE_MONTHLY,
        "combined_minimum_odvody": c.MIN_ODVODY_MONTHLY,
    }


@router.get("/compare")
async def compare_scenarios(
    monthly_revenue: float,
    scenario: str = "all",
):
    """
    Compare different business scenarios.

    Compares živnosť with paušál, živnosť with actual expenses, and s.r.o.
    """
    service = ProfitCalculatorService()
    scenarios = {}

    # Živnosť with paušál
    if scenario in ["all", "zivnost_pausal"]:
        result = service.calculate(ProfitCalculation(
            monthly_revenue=monthly_revenue,
            monthly_expenses=monthly_revenue * 0.3,  # Assume 30% actual
            business_form=BusinessForm.ZIVNOST,
            expense_type=ExpenseType.PAUSAL,
        ))
        scenarios["zivnost_pausal"] = {
            "name": "Živnosť (paušálne výdavky 60%)",
            "monthly_profit_net": result.monthly_profit_net,
            "effective_tax_rate": result.effective_tax_rate,
        }

    # Živnosť with actual expenses (30%)
    if scenario in ["all", "zivnost_actual"]:
        result = service.calculate(ProfitCalculation(
            monthly_revenue=monthly_revenue,
            monthly_expenses=monthly_revenue * 0.3,
            business_form=BusinessForm.ZIVNOST,
            expense_type=ExpenseType.SKUTOCNE,
        ))
        scenarios["zivnost_actual_30"] = {
            "name": "Živnosť (skutočné výdavky 30%)",
            "monthly_profit_net": result.monthly_profit_net,
            "effective_tax_rate": result.effective_tax_rate,
        }

    # Živnosť with actual expenses (50%)
    if scenario in ["all", "zivnost_actual_high"]:
        result = service.calculate(ProfitCalculation(
            monthly_revenue=monthly_revenue,
            monthly_expenses=monthly_revenue * 0.5,
            business_form=BusinessForm.ZIVNOST,
            expense_type=ExpenseType.SKUTOCNE,
        ))
        scenarios["zivnost_actual_50"] = {
            "name": "Živnosť (skutočné výdavky 50%)",
            "monthly_profit_net": result.monthly_profit_net,
            "effective_tax_rate": result.effective_tax_rate,
        }

    # Find best option
    best = max(scenarios.items(), key=lambda x: x[1]["monthly_profit_net"])

    return {
        "monthly_revenue": monthly_revenue,
        "scenarios": scenarios,
        "recommended": {
            "key": best[0],
            "name": best[1]["name"],
            "reason": f"Najvyšší čistý zisk €{best[1]['monthly_profit_net']}/mesiac",
        },
    }
