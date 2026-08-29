from __future__ import annotations

from datetime import date
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Session

from models import Budget, Expense, Income
from utils import month_date_range


ZERO = Decimal("0.00")


def dec(value) -> Decimal:
    return Decimal(str(value or 0)).quantize(Decimal("0.01"))


def get_total_income(db: Session, user_id: int) -> Decimal:
    return dec(
        db.query(func.coalesce(func.sum(Income.amount), 0))
        .filter(Income.user_id == user_id)
        .scalar()
    )


def get_total_expenses(db: Session, user_id: int) -> Decimal:
    return dec(
        db.query(func.coalesce(func.sum(Expense.amount), 0))
        .filter(Expense.user_id == user_id)
        .scalar()
    )


def calculate_balance(db: Session, user_id: int) -> Decimal:
    return get_total_income(db, user_id) - get_total_expenses(db, user_id)


def get_income_between(db: Session, user_id: int, start_date: date, end_date: date) -> Decimal:
    return dec(
        db.query(func.coalesce(func.sum(Income.amount), 0))
        .filter(
            Income.user_id == user_id,
            Income.date >= start_date,
            Income.date < end_date,
        )
        .scalar()
    )


def get_expenses_between(db: Session, user_id: int, start_date: date, end_date: date) -> Decimal:
    return dec(
        db.query(func.coalesce(func.sum(Expense.amount), 0))
        .filter(
            Expense.user_id == user_id,
            Expense.date >= start_date,
            Expense.date < end_date,
        )
        .scalar()
    )


def get_budget(db: Session, user_id: int, month: str) -> Budget | None:
    return (
        db.query(Budget)
        .filter(Budget.user_id == user_id, Budget.month == month)
        .first()
    )


def calculate_remaining_budget(budget_amount: Decimal, spending: Decimal) -> Decimal:
    return dec(budget_amount) - dec(spending)


def calculate_budget_usage(budget_amount: Decimal, spending: Decimal) -> Decimal:
    budget_amount = dec(budget_amount)
    spending = dec(spending)
    if budget_amount <= 0:
        return ZERO
    return ((spending / budget_amount) * 100).quantize(Decimal("0.01"))


def is_budget_exceeded(budget_amount: Decimal, spending: Decimal) -> bool:
    return dec(budget_amount) > 0 and dec(spending) > dec(budget_amount)


def get_category_spending(db: Session, user_id: int, start_date: date, end_date: date):
    rows = (
        db.query(Expense.category, func.sum(Expense.amount))
        .filter(
            Expense.user_id == user_id,
            Expense.date >= start_date,
            Expense.date < end_date,
        )
        .group_by(Expense.category)
        .order_by(func.sum(Expense.amount).desc())
        .all()
    )
    return [{"category": category, "amount": dec(amount)} for category, amount in rows]


def get_month_summary(db: Session, user_id: int, start_date: date, end_date: date, month: str):
    income = get_income_between(db, user_id, start_date, end_date)
    spending = get_expenses_between(db, user_id, start_date, end_date)
    budget = get_budget(db, user_id, month)
    budget_amount = dec(budget.amount) if budget else ZERO
    return {
        "month": month,
        "income": income,
        "spending": spending,
        "budget": budget_amount,
        "remaining": calculate_remaining_budget(budget_amount, spending),
        "usage_percentage": calculate_budget_usage(budget_amount, spending),
        "is_over_budget": is_budget_exceeded(budget_amount, spending),
    }
