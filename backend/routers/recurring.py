from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from dependencies import get_current_user
from models import RecurringTransaction, User
from schemas import MessageResponse, RecurringTransactionCreate, RecurringTransactionResponse, RecurringTransactionUpdate

router = APIRouter()


@router.get("", response_model=list[RecurringTransactionResponse])
def list_recurring(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(RecurringTransaction).filter(RecurringTransaction.user_id == current_user.id).order_by(RecurringTransaction.next_due_date).all()


@router.post("", response_model=RecurringTransactionResponse, status_code=status.HTTP_201_CREATED)
def create_recurring(payload: RecurringTransactionCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = RecurringTransaction(user_id=current_user.id, transaction_type=payload.transaction_type, name=payload.name, amount=payload.amount, category_or_source=payload.category_or_source, payment_method=payload.payment_method, notes=payload.notes, frequency=payload.frequency, next_due_date=payload.start_date)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.patch("/{recurring_id}", response_model=RecurringTransactionResponse)
def update_recurring(recurring_id: int, payload: RecurringTransactionUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(RecurringTransaction).filter(RecurringTransaction.id == recurring_id, RecurringTransaction.user_id == current_user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Recurring transaction not found.")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/{recurring_id}", response_model=MessageResponse)
def delete_recurring(recurring_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(RecurringTransaction).filter(RecurringTransaction.id == recurring_id, RecurringTransaction.user_id == current_user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Recurring transaction not found.")
    db.delete(item)
    db.commit()
    return {"message": "Recurring transaction deleted."}
