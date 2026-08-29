from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

from sqlalchemy import func
from sqlalchemy.orm import Session

from models import Expense, Income, PattyConversation, PattyMessage, User


def _now():
    return datetime.now(timezone.utc)


def _money(value) -> Decimal:
    return Decimal(str(value or 0)).quantize(Decimal("0.01"))


def create_conversation(db: Session, user_id: int):
    conversation = PattyConversation(id=str(uuid4()), user_id=user_id, title="New conversation")
    db.add(conversation)
    db.commit()
    db.refresh(conversation)
    return conversation


def get_user_conversations(db: Session, user_id: int):
    return db.query(PattyConversation).filter(
        PattyConversation.user_id == user_id
    ).order_by(PattyConversation.updated_at.desc()).all()


def get_owned_conversation(db: Session, user_id: int, conversation_id: str):
    return db.query(PattyConversation).filter(
        PattyConversation.id == conversation_id,
        PattyConversation.user_id == user_id,
    ).first()


def get_conversation_history(db: Session, user_id: int, conversation_id: str):
    return get_owned_conversation(db, user_id, conversation_id)


def delete_conversation(db: Session, user_id: int, conversation_id: str) -> bool:
    conversation = get_owned_conversation(db, user_id, conversation_id)
    if not conversation:
        return False
    db.delete(conversation)
    db.commit()
    return True


def clear_conversation(db: Session, user_id: int, conversation_id: str) -> bool:
    conversation = get_owned_conversation(db, user_id, conversation_id)
    if not conversation:
        return False
    conversation.messages.clear()
    conversation.updated_at = _now()
    db.commit()
    return True


def financial_context(db: Session, user_id: int):
    income = _money(
        db.query(func.coalesce(func.sum(Income.amount), 0))
        .filter(Income.user_id == user_id).scalar()
    )
    expenses = _money(
        db.query(func.coalesce(func.sum(Expense.amount), 0))
        .filter(Expense.user_id == user_id).scalar()
    )
    categories = db.query(
        Expense.category, func.sum(Expense.amount)
    ).filter(
        Expense.user_id == user_id
    ).group_by(Expense.category).order_by(func.sum(Expense.amount).desc()).limit(5).all()

    return {
        "income": income,
        "expenses": expenses,
        "balance": income - expenses,
        "categories": [(category, _money(amount)) for category, amount in categories],
    }


def _reply(message: str, context: dict) -> str:
    text = message.lower()
    if "balance" in text or "how much money" in text:
        return f"Your recorded balance is {context['balance']:.2f}. Recorded income is {context['income']:.2f} and expenses are {context['expenses']:.2f}."
    if "spend" in text or "expense" in text:
        if context["categories"]:
            top = ", ".join(f"{name} ({amount:.2f})" for name, amount in context["categories"])
            return f"You have recorded {context['expenses']:.2f} in expenses. Your top categories are {top}."
        return "You don't have any recorded expenses yet."
    if "income" in text or "earned" in text:
        return f"You have recorded {context['income']:.2f} in income."
    if "budget" in text or "save" in text:
        return "A useful starting point is to review your income, recurring expenses, and highest spending categories before setting a monthly budget."
    return "I can help you understand your recorded income, expenses, balance, spending categories, and budgets. Ask me a specific question about your finances."


def send_message(db: Session, user: User, conversation_id: str | None, message: str):
    message = message.strip()
    if not message:
        raise ValueError("Message cannot be empty.")

    conversation = (
        get_owned_conversation(db, user.id, conversation_id)
        if conversation_id else None
    )
    if conversation_id and not conversation:
        raise ValueError("Conversation not found.")

    if not conversation:
        conversation = PattyConversation(
            id=str(uuid4()),
            user_id=user.id,
            title=message[:60],
        )
        db.add(conversation)
        db.flush()

    user_message = PattyMessage(
        id=str(uuid4()),
        conversation_id=conversation.id,
        role="user",
        content=message,
    )
    db.add(user_message)

    reply = _reply(message, financial_context(db, user.id))
    assistant_message = PattyMessage(
        id=str(uuid4()),
        conversation_id=conversation.id,
        role="assistant",
        content=reply,
    )
    db.add(assistant_message)
    conversation.updated_at = _now()
    db.commit()
    db.refresh(assistant_message)

    return conversation.id, assistant_message
