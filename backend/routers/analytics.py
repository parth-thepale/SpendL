from __future__ import annotations

from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from database import get_db
from dependencies import get_current_user
from models import User
from schemas import (
    AnalyticsOverview,
    BudgetAnalytics,
    CategoryAnalytics,
    DailyAnalytics,
    InsightResponse,
    MonthlyAnalytics,
)
from services.analytics_service import (
    get_analytics_overview,
    get_budget_analytics,
    get_category_spending,
    get_daily_spending,
    get_financial_insights,
    get_monthly_spending,
    get_spending_trends,
)
from utils import current_month, month_date_range


router = APIRouter()


def period(start_date: date | None, end_date: date | None):
    if start_date and end_date:
        return start_date, end_date
    month = current_month()
    return month_date_range(month)


@router.get("/overview", response_model=AnalyticsOverview)
def overview(
    start_date: date | None = None,
    end_date: date | None = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    start, end = period(start_date, end_date)
    return get_analytics_overview(db, current_user.id, start, end)


@router.get("/categories", response_model=list[CategoryAnalytics])
def categories(
    start_date: date | None = None,
    end_date: date | None = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    start, end = period(start_date, end_date)
    return get_category_spending(db, current_user.id, start, end)


@router.get("/daily", response_model=list[DailyAnalytics])
def daily(
    start_date: date | None = None,
    end_date: date | None = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    start, end = period(start_date, end_date)
    trends = get_spending_trends(db, current_user.id, start, end)
    return trends


@router.get("/monthly", response_model=list[MonthlyAnalytics])
def monthly(
    start_date: date | None = None,
    end_date: date | None = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    start, end = period(start_date, end_date)
    return get_monthly_spending(db, current_user.id, start, end)


@router.get("/budget", response_model=BudgetAnalytics | None)
def budget(
    month: str = Query(default=None, pattern=r"^\d{4}-(0[1-9]|1[0-2])$"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return get_budget_analytics(db, current_user.id, month or current_month())


@router.get("/insights", response_model=list[InsightResponse])
def insights(
    month: str = Query(default=None, pattern=r"^\d{4}-(0[1-9]|1[0-2])$"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    selected_month = month or current_month()
    start, end = month_date_range(selected_month)
    return get_financial_insights(db, current_user.id, start, end, selected_month)
