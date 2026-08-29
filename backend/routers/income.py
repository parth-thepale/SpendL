from __future__ import annotations

from datetime import date
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from dependencies import get_current_user
from models import Income, User
from schemas import IncomeCreate, IncomeResponse, IncomeUpdate, MessageResponse


router = APIRouter()


@router.get("", response_model=list[IncomeResponse])
def list_income(
    search: str | None = None,
    source: str | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(Income).filter(Income.user_id == current_user.id)
    if search:
        query = query.filter(Income.name.ilike(f"%{search}%"))
    if source:
        query = query.filter(Income.source == source)
    if start_date:
        query = query.filter(Income.date >= start_date)
    if end_date:
        query = query.filter(Income.date <= end_date)
    return query.order_by(Income.date.desc(), Income.id.desc()).all()


@router.post("", response_model=IncomeResponse, status_code=status.HTTP_201_CREATED)
def create_income(
    payload: IncomeCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    item = Income(user_id=current_user.id, **payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.get("/{income_id}", response_model=IncomeResponse)
def get_income(
    income_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    item = db.query(Income).filter(
        Income.id == income_id,
        Income.user_id == current_user.id,
    ).first()
    if not item:
        raise HTTPException(status_code=404, detail="Income record not found.")
    return item


@router.patch("/{income_id}", response_model=IncomeResponse)
def update_income(
    income_id: int,
    payload: IncomeUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    item = db.query(Income).filter(
        Income.id == income_id,
        Income.user_id == current_user.id,
    ).first()
    if not item:
        raise HTTPException(status_code=404, detail="Income record not found.")

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)
    return item


@router.delete("/{income_id}", response_model=MessageResponse)
def delete_income(
    income_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    item = db.query(Income).filter(
        Income.id == income_id,
        Income.user_id == current_user.id,
    ).first()
    if not item:
        raise HTTPException(status_code=404, detail="Income record not found.")
    db.delete(item)
    db.commit()
    return MessageResponse(message="Income deleted successfully.")
