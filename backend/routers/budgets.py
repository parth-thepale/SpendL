from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from dependencies import get_current_user
from models import Budget, User
from schemas import BudgetCreate, BudgetResponse, BudgetSummary, BudgetUpdate, MessageResponse
from services.finance_service import get_month_summary
from utils import month_date_range


router = APIRouter()


@router.get("", response_model=list[BudgetResponse])
def list_budgets(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return db.query(Budget).filter(
        Budget.user_id == current_user.id
    ).order_by(Budget.month.desc()).all()


@router.post("", response_model=BudgetResponse, status_code=status.HTTP_201_CREATED)
def create_budget(
    payload: BudgetCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if db.query(Budget).filter(
        Budget.user_id == current_user.id,
        Budget.month == payload.month,
    ).first():
        raise HTTPException(status_code=409, detail="A budget already exists for this month.")

    budget = Budget(user_id=current_user.id, **payload.model_dump())
    db.add(budget)
    db.commit()
    db.refresh(budget)
    return budget


@router.get("/{month}", response_model=BudgetSummary)
def get_budget(
    month: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    start, end = month_date_range(month)
    return get_month_summary(db, current_user.id, start, end, month)


@router.patch("/{month}", response_model=BudgetResponse)
def update_budget(
    month: str,
    payload: BudgetUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    budget = db.query(Budget).filter(
        Budget.user_id == current_user.id,
        Budget.month == month,
    ).first()
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found.")
    budget.amount = payload.amount
    db.commit()
    db.refresh(budget)
    return budget


@router.delete("/{month}", response_model=MessageResponse)
def delete_budget(
    month: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    budget = db.query(Budget).filter(
        Budget.user_id == current_user.id,
        Budget.month == month,
    ).first()
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found.")
    db.delete(budget)
    db.commit()
    return MessageResponse(message="Budget deleted successfully.")
