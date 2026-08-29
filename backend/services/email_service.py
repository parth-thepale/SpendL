from __future__ import annotations

import os
import smtplib
import ssl
from email.message import EmailMessage


def build_password_reset_email(recipient_email: str, reset_token: str) -> EmailMessage:
    frontend_url = os.getenv("FRONTEND_URL", "http://localhost:3000").rstrip("/")
    reset_url = f"{frontend_url}/reset-password?token={reset_token}"

    message = EmailMessage()
    message["From"] = os.getenv("EMAIL_FROM", "no-reply@spendl.local")
    message["To"] = recipient_email
    message["Subject"] = "Reset your SpendL password"
    message.set_content(
        f"Hello,\n\nUse this link to reset your SpendL password:\n\n{reset_url}\n\n"
        "This link expires in 30 minutes and can only be used once.\n\nSpendL"
    )
    return message


def send_password_reset_email(recipient_email: str, reset_token: str) -> bool:
    host = os.getenv("SMTP_HOST", "").strip()
    if not host:
        # Development mode: no SMTP configured.
        return False

    message = build_password_reset_email(recipient_email, reset_token)
    port = int(os.getenv("SMTP_PORT", "587"))
    username = os.getenv("SMTP_USERNAME", "")
    password = os.getenv("SMTP_PASSWORD", "")
    use_tls = os.getenv("SMTP_USE_TLS", "true").lower() == "true"

    with smtplib.SMTP(host, port, timeout=20) as smtp:
        if use_tls:
            smtp.starttls(context=ssl.create_default_context())
        if username:
            smtp.login(username, password)
        smtp.send_message(message)
    return True
