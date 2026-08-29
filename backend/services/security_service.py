from __future__ import annotations

import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import PasswordResetToken, User
from services.auth_service import hash_password


RESET_TOKEN_EXPIRE_MINUTES = 30


def _token_hash(raw_token: str) -> str:
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def create_password_reset_token(db: Session, user: User) -> str:
    db.query(PasswordResetToken).filter(
        PasswordResetToken.user_id == user.id,
        PasswordResetToken.used.is_(False),
    ).update({"used": True}, synchronize_session=False)

    raw_token = secrets.token_urlsafe(48)
    token = PasswordResetToken(
        user_id=user.id,
        token=_token_hash(raw_token),
        expires_at=datetime.now(timezone.utc) + timedelta(minutes=RESET_TOKEN_EXPIRE_MINUTES),
        used=False,
    )
    db.add(token)
    db.commit()
    return raw_token


def get_valid_reset_token(db: Session, raw_token: str):
    token = db.query(PasswordResetToken).filter(
        PasswordResetToken.token == _token_hash(raw_token),
        PasswordResetToken.used.is_(False),
    ).first()
    if not token:
        return None

    expires = token.expires_at
    if expires.tzinfo is None:
        expires = expires.replace(tzinfo=timezone.utc)
    if expires <= datetime.now(timezone.utc):
        return None
    return token


def reset_password(db: Session, raw_token: str, new_password: str) -> User:
    token = get_valid_reset_token(db, raw_token)
    if not token:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid or expired password reset token.")

    user = db.query(User).filter(User.id == token.user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid password reset request.")

    user.hashed_password = hash_password(new_password)
    token.used = True
    db.commit()
    db.refresh(user)
    return user
