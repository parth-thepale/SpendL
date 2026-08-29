from __future__ import annotations

from datetime import date
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Session

from models import Budget, Expense, Notification
from utils import month_date_range


def _month_spending(db: Session, user_id: int, month: str) -> Decimal:
    start, end = month_date_range(month)
    total = db.query(func.coalesce(func.sum(Expense.amount), 0)).filter(
        Expense.user_id == user_id,
        Expense.date >= start,
        Expense.date < end,
    ).scalar()
    return Decimal(str(total or 0))


def create_notification(db: Session, user_id: int, title: str, message: str, notification_type: str = "info"):
    item = Notification(
        user_id=user_id,
        title=title,
        message=message,
        type=notification_type,
        is_read=False,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def create_budget_notification(db: Session, user_id: int, month: str):
    budget = db.query(Budget).filter(Budget.user_id == user_id, Budget.month == month).first()
    if not budget:
        return None

    spending = _month_spending(db, user_id, month)
    amount = Decimal(str(budget.amount))
    if amount <= 0:
        return None

    usage = spending / amount * 100

    if spending > amount:
        notification_type = "budget_exceeded"
        title = "Budget exceeded"
        message = f"Your {month} budget has been exceeded by {spending - amount:.2f}."
    elif usage >= 80:
        notification_type = "budget_warning"
        title = "Budget approaching limit"
        message = f"You have used {usage:.2f}% of your {month} budget, with {amount - spending:.2f} remaining."
    else:
        return None

    duplicate = db.query(Notification).filter(
        Notification.user_id == user_id,
        Notification.type == notification_type,
        Notification.message.contains(month),
    ).first()
    if duplicate:
        return None

    return create_notification(db, user_id, title, message, notification_type)


def check_budget_after_expense(db: Session, user_id: int, expense_date: date):
    return create_budget_notification(db, user_id, expense_date.strftime("%Y-%m"))


def get_unread_count(db: Session, user_id: int) -> int:
    return db.query(Notification).filter(
        Notification.user_id == user_id,
        Notification.is_read.is_(False),
    ).count()


def mark_as_read(db: Session, user_id: int, notification_id: int):
    item = db.query(Notification).filter(
        Notification.id == notification_id,
        Notification.user_id == user_id,
    ).first()
    if not item:
        return None
    item.is_read = True
    db.commit()
    db.refresh(item)
    return item


def mark_all_as_read(db: Session, user_id: int) -> int:
    items = db.query(Notification).filter(
        Notification.user_id == user_id,
        Notification.is_read.is_(False),
    ).all()
    for item in items:
        item.is_read = True
    db.commit()
    return len(items)


def delete_notification(db: Session, user_id: int, notification_id: int) -> bool:
    item = db.query(Notification).filter(
        Notification.id == notification_id,
        Notification.user_id == user_id,
    ).first()
    if not item:
        return False
    db.delete(item)
    db.commit()
    return True


def delete_all_notifications(db: Session, user_id: int) -> int:
    items = db.query(Notification).filter(Notification.user_id == user_id).all()
    for item in items:
        db.delete(item)
    db.commit()
    return len(items)
