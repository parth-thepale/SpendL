"""Authentication helpers kept at the backend root for compatibility."""

from services.auth_service import (
    authenticate_user,
    create_access_token,
    create_user,
    decode_access_token,
    hash_password,
    verify_password,
)

__all__ = [
    "authenticate_user",
    "create_access_token",
    "create_user",
    "decode_access_token",
    "hash_password",
    "verify_password",
]
