from __future__ import annotations

from collections import defaultdict
from datetime import date
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Session

from models import Budget, Expense, Income
from utils import calculate_percentage, month_date_range
from services.finance_service import dec


def get_analytics_overview(db: Session, user_id: int, start_date: date, end_date: date):
    query = db.query(Expense).filter(
        Expense.user_id == user_id,
        Expense.date >= start_date,
        Expense.date < end_date,
    )
    total_spending = dec(query.with_entities(func.sum(Expense.amount)).scalar())
    count = query.with_entities(func.count(Expense.id)).scalar() or 0
    average = dec(query.with_entities(func.avg(Expense.amount)).scalar())
    largest = dec(query.with_entities(func.max(Expense.amount)).scalar())
    income = dec(
        db.query(Income).filter(
            Income.user_id == user_id,
            Income.date >= start_date,
            Income.date < end_date,
        ).with_entities(func.sum(Income.amount)).scalar()
    )
    return {
        "total_spending": total_spending,
        "total_income": income,
        "number_of_transactions": int(count),
        "average_expense": average,
        "largest_expense": largest,
    }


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
    total = sum((dec(amount) for _, amount in rows), Decimal("0.00"))
    return [
        {
            "category": category,
            "amount": dec(amount),
            "percentage": calculate_percentage(dec(amount), total),
        }
        for category, amount in rows
    ]


def get_daily_spending(db: Session, user_id: int, start_date: date, end_date: date):
    rows = (
        db.query(Expense.date, func.sum(Expense.amount))
        .filter(
            Expense.user_id == user_id,
            Expense.date >= start_date,
            Expense.date < end_date,
        )
        .group_by(Expense.date)
        .order_by(Expense.date)
        .all()
    )
    return [{"date": d, "amount": dec(amount)} for d, amount in rows]


def get_monthly_spending(db: Session, user_id: int, start_date: date, end_date: date):
    rows = (
        db.query(Expense.date, Expense.amount)
        .filter(
            Expense.user_id == user_id,
            Expense.date >= start_date,
            Expense.date < end_date,
        )
        .order_by(Expense.date)
        .all()
    )
    totals = defaultdict(lambda: Decimal("0.00"))
    for d, amount in rows:
        totals[d.strftime("%Y-%m")] += dec(amount)
    return [{"month": month, "amount": amount} for month, amount in sorted(totals.items())]


def get_spending_trends(db: Session, user_id: int, start_date: date, end_date: date):
    expenses = dict(
        (
            d,
            dec(amount),
        )
        for d, amount in (
            db.query(Expense.date, func.sum(Expense.amount))
            .filter(
                Expense.user_id == user_id,
                Expense.date >= start_date,
                Expense.date < end_date,
            )
            .group_by(Expense.date)
            .all()
        )
    )
    incomes = dict(
        (
            d,
            dec(amount),
        )
        for d, amount in (
            db.query(Income.date, func.sum(Income.amount))
            .filter(
                Income.user_id == user_id,
                Income.date >= start_date,
                Income.date < end_date,
            )
            .group_by(Income.date)
            .all()
        )
    )
    result = []
    current = start_date
    while current < end_date:
        result.append({
            "date": current,
            "spending": expenses.get(current, Decimal("0.00")),
            "income": incomes.get(current, Decimal("0.00")),
        })
        current = date.fromordinal(current.toordinal() + 1)
    return result


def get_budget_analytics(db: Session, user_id: int, month: str):
    budget = db.query(Budget).filter(
        Budget.user_id == user_id,
        Budget.month == month,
    ).first()
    if not budget:
        return None

    start, end = month_date_range(month)
    spending = dec(
        db.query(func.sum(Expense.amount))
        .filter(
            Expense.user_id == user_id,
            Expense.date >= start,
            Expense.date < end,
        )
        .scalar()
    )
    amount = dec(budget.amount)
    usage = Decimal("0.00") if amount <= 0 else ((spending / amount) * 100).quantize(Decimal("0.01"))
    return {
        "month": month,
        "budget": amount,
        "actual_spending": spending,
        "remaining": amount - spending,
        "usage_percentage": usage,
        "is_over_budget": spending > amount,
    }


def get_top_expenses(db: Session, user_id: int, start_date: date, end_date: date, limit: int = 10):
    return (
        db.query(Expense)
        .filter(
            Expense.user_id == user_id,
            Expense.date >= start_date,
            Expense.date < end_date,
        )
        .order_by(Expense.amount.desc(), Expense.date.desc())
        .limit(max(1, min(limit, 100)))
        .all()
    )


def get_financial_insights(db: Session, user_id: int, start_date: date, end_date: date, month: str):
    overview = get_analytics_overview(db, user_id, start_date, end_date)
    categories = get_category_spending(db, user_id, start_date, end_date)
    budget = get_budget_analytics(db, user_id, month)
    insights = []

    if overview["total_spending"] == 0:
        return [{"type": "info", "title": "No spending recorded", "message": "No expenses have been recorded for this period."}]

    if categories:
        top = categories[0]
        insights.append({
            "type": "category",
            "title": "Top spending category",
            "message": f"{top['category']} is your highest spending category at {top['amount']:.2f}, accounting for {top['percentage']:.2f}% of spending.",
        })

    if overview["average_expense"] > 0:
        insights.append({
            "type": "average",
            "title": "Average expense",
            "message": f"Your average expense is {overview['average_expense']:.2f}.",
        })

    if budget:
        if budget["is_over_budget"]:
            insights.append({
                "type": "budget",
                "title": "Budget exceeded",
                "message": f"You have exceeded your monthly budget by {abs(budget['remaining']):.2f}.",
            })
        elif budget["usage_percentage"] >= 80:
            insights.append({
                "type": "budget_warning",
                "title": "Budget approaching limit",
                "message": f"You have used {budget['usage_percentage']:.2f}% of your monthly budget.",
            })

    return insights
