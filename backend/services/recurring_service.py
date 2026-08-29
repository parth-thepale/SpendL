from __future__ import annotations

import calendar
from datetime import date, timedelta

from sqlalchemy.orm import Session

from models import Expense, Income, RecurringTransaction


def next_occurrence(value: date, frequency: str) -> date:
    if frequency == "weekly":
        return value + timedelta(days=7)
    month = value.month + 1
    year = value.year
    if month == 13:
        year, month = year + 1, 1
    return date(year, month, min(value.day, calendar.monthrange(year, month)[1]))


def process_due_recurring(db: Session, user_id: int, today: date | None = None) -> int:
    today = today or date.today()
    records = db.query(RecurringTransaction).filter(
        RecurringTransaction.user_id == user_id,
        RecurringTransaction.is_active.is_(True),
        RecurringTransaction.next_due_date <= today,
    ).all()
    created = 0
    for record in records:
        # Cap historical catch-up so a malformed old record cannot generate an unbounded number of entries.
        for _ in range(120):
            if record.next_due_date > today:
                break
            if record.transaction_type == "expense":
                db.add(Expense(user_id=user_id, name=record.name, amount=record.amount, category=record.category_or_source, date=record.next_due_date, payment_method=record.payment_method or "Other", notes=record.notes))
            else:
                db.add(Income(user_id=user_id, name=record.name, amount=record.amount, source=record.category_or_source, date=record.next_due_date, notes=record.notes))
            record.next_due_date = next_occurrence(record.next_due_date, record.frequency)
            created += 1
    if created:
        db.commit()
    return created
