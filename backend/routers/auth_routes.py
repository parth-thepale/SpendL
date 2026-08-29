from __future__ import annotations

import os

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from dependencies import get_current_user
from models import User
from schemas import (
    ForgotPasswordRequest,
    LoginRequest,
    MessageResponse,
    ResetPasswordRequest,
    SignupRequest,
    TokenResponse,
    UserResponse,
)
from services.auth_service import (
    authenticate_user,
    create_access_token,
    create_user,
)
from services.email_service import send_password_reset_email
from services.security_service import (
    create_password_reset_token,
    reset_password,
)


router = APIRouter()


@router.post(
    "/signup",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def signup(
    payload: SignupRequest,
    db: Session = Depends(get_db),
):
    return create_user(
        db,
        payload.name,
        payload.email,
        payload.password,
    )


@router.post(
    "/login",
    response_model=TokenResponse,
)
def login(
    payload: LoginRequest,
    db: Session = Depends(get_db),
):
    user = authenticate_user(
        db,
        payload.email,
        payload.password,
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return TokenResponse(
        access_token=create_access_token(
            user.id,
            user.email,
        )
    )


@router.get(
    "/me",
    response_model=UserResponse,
)
def me(
    current_user: User = Depends(get_current_user),
):
    return current_user


@router.post(
    "/forgot-password",
    response_model=MessageResponse,
)
def forgot_password(
    payload: ForgotPasswordRequest,
    db: Session = Depends(get_db),
):
    """
    Request a password reset.

    The production response deliberately does not reveal whether
    the email exists.

    The response intentionally does not reveal whether an account exists
    or expose a reset token.
    """

    normalized_email = payload.email.strip().lower()

    user = (
        db.query(User)
        .filter(User.email == normalized_email)
        .first()
    )

    if user is None:
        return MessageResponse(
            message=(
                "If an account with that email exists, "
                "password reset instructions have been sent."
            )
        )

    token = create_password_reset_token(
        db,
        user,
    )

    email_sent = send_password_reset_email(
        user.email,
        token,
    )

    return MessageResponse(
        message=(
            "If an account with that email exists, "
            "password reset instructions have been sent."
        )
    )


@router.post(
    "/reset-password",
    response_model=MessageResponse,
)
def reset_password_route(
    payload: ResetPasswordRequest,
    db: Session = Depends(get_db),
):
    reset_password(
        db,
        payload.token,
        payload.new_password,
    )

    return MessageResponse(
        message="Password reset successfully."
    )
