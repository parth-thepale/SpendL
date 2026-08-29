"""Compatibility facade for commonly used finance services."""

from services.analytics_service import (
    get_analytics_overview,
    get_category_spending,
    get_daily_spending,
    get_financial_insights,
    get_monthly_spending,
)
from services.finance_service import (
    calculate_balance,
    calculate_budget_usage,
    calculate_remaining_budget,
    get_expenses_between,
    get_income_between,
    get_total_expenses,
    get_total_income,
)

__all__ = [
    "calculate_balance",
    "calculate_budget_usage",
    "calculate_remaining_budget",
    "get_analytics_overview",
    "get_category_spending",
    "get_daily_spending",
    "get_expenses_between",
    "get_financial_insights",
    "get_income_between",
    "get_monthly_spending",
    "get_total_expenses",
    "get_total_income",
]
