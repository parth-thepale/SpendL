from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from dependencies import get_current_user
from models import Expense, Income, User
from schemas import DashboardRecentTransaction, DashboardResponse
from services.finance_service import calculate_balance, get_expenses_between, get_total_expenses, get_total_income
from utils import current_month, month_date_range


router = APIRouter()


@router.get("", response_model=DashboardResponse)
def dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    month = current_month()
    start, end = month_date_range(month)

    total_income = get_total_income(db, current_user.id)
    total_expenses = get_total_expenses(db, current_user.id)
    monthly_spending = get_expenses_between(db, current_user.id, start, end)

    from services.finance_service import get_budget, calculate_budget_usage, calculate_remaining_budget

    budget = get_budget(db, current_user.id, month)
    budget_amount = budget.amount if budget else 0
    remaining = calculate_remaining_budget(budget_amount, monthly_spending)
    usage = calculate_budget_usage(budget_amount, monthly_spending)

    expenses = db.query(Expense).filter(
        Expense.user_id == current_user.id
    ).order_by(Expense.date.desc(), Expense.id.desc()).limit(5).all()

    incomes = db.query(Income).filter(
        Income.user_id == current_user.id
    ).order_by(Income.date.desc(), Income.id.desc()).limit(5).all()

    transactions = [
        DashboardRecentTransaction(
            id=item.id,
            type="expense",
            name=item.name,
            amount=item.amount,
            category_or_source=item.category,
            date=item.date,
            payment_method=item.payment_method,
        )
        for item in expenses
    ] + [
        DashboardRecentTransaction(
            id=item.id,
            type="income",
            name=item.name,
            amount=item.amount,
            category_or_source=item.source,
            date=item.date,
            payment_method=None,
        )
        for item in incomes
    ]

    transactions.sort(key=lambda item: item.date, reverse=True)

    return DashboardResponse(
        total_balance=calculate_balance(db, current_user.id),
        total_income=total_income,
        total_expenses=total_expenses,
        monthly_spending=monthly_spending,
        monthly_budget=budget_amount,
        remaining_monthly_budget=remaining,
        budget_usage_percentage=usage,
        recent_transactions=transactions[:10],
    )
