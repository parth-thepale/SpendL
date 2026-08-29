from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from dependencies import get_current_user
from models import User
from schemas import (
    PattyConversationResponse,
    PattyHistoryResponse,
    PattyMessageRequest,
    PattyMessageResponse,
)
from services.patty_service import (
    clear_conversation,
    create_conversation,
    delete_conversation,
    get_conversation_history,
    get_user_conversations,
    send_message,
)


router = APIRouter()


@router.get("/conversations", response_model=list[PattyConversationResponse])
def conversations(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return get_user_conversations(db, current_user.id)


@router.post("/conversations", response_model=PattyConversationResponse)
def new_conversation(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return create_conversation(db, current_user.id)


@router.get("/conversations/{conversation_id}", response_model=PattyHistoryResponse)
def conversation(
    conversation_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    item = get_conversation_history(db, current_user.id, conversation_id)
    if not item:
        raise HTTPException(status_code=404, detail="Conversation not found.")
    return item


@router.post("/message", response_model=PattyMessageResponse)
def message(
    payload: PattyMessageRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    try:
        conversation_id, assistant_message = send_message(
            db, current_user, payload.conversation_id, payload.message
        )
        return {
            "conversation_id": conversation_id,
            "message": assistant_message,
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.delete("/conversations/{conversation_id}/messages")
def clear(
    conversation_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not clear_conversation(db, current_user.id, conversation_id):
        raise HTTPException(status_code=404, detail="Conversation not found.")
    return {"message": "Conversation messages cleared successfully."}


@router.delete("/conversations/{conversation_id}")
def delete(
    conversation_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not delete_conversation(db, current_user.id, conversation_id):
        raise HTTPException(status_code=404, detail="Conversation not found.")
    return {"message": "Conversation deleted successfully."}
