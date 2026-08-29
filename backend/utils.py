from __future__ import annotations

from datetime import date
from decimal import Decimal


def month_date_range(month: str) -> tuple[date, date]:
    """
    Return the start and exclusive end date for a YYYY-MM month.

    Example:
        month_date_range("2026-08")
        -> (date(2026, 8, 1), date(2026, 9, 1))
    """
    if not isinstance(month, str):
        raise ValueError("Month must be provided as YYYY-MM.")

    month = month.strip()

    parts = month.split("-")

    if len(parts) != 2:
        raise ValueError(
            "Invalid month format. Expected YYYY-MM."
        )

    try:
        year = int(parts[0])
        month_number = int(parts[1])
    except ValueError as exc:
        raise ValueError(
            "Invalid month format. Expected YYYY-MM."
        ) from exc

    if not 1 <= year <= 9999:
        raise ValueError(
            "Invalid year. Expected a year between 1 and 9999."
        )

    if not 1 <= month_number <= 12:
        raise ValueError(
            "Invalid month. Expected a value between 01 and 12."
        )

    start = date(
        year,
        month_number,
        1,
    )

    if month_number == 12:
        end = date(
            year + 1,
            1,
            1,
        )
    else:
        end = date(
            year,
            month_number + 1,
            1,
        )

    return start, end


def current_month() -> str:
    """Return the current month in YYYY-MM format."""
    today = date.today()
    return today.strftime("%Y-%m")


def calculate_percentage(
    value: Decimal,
    total: Decimal,
) -> Decimal:
    """Calculate a percentage safely."""
    value = Decimal(str(value or 0))
    total = Decimal(str(total or 0))

    if total <= 0:
        return Decimal("0.00")

    return (
        (value / total) * Decimal("100")
    ).quantize(
        Decimal("0.01")
    )


def validate_month(month: str) -> bool:
    """Return True when month is a valid YYYY-MM value."""
    if not isinstance(month, str):
        return False

    month = month.strip()
    parts = month.split("-")

    if len(parts) != 2:
        return False

    try:
        year = int(parts[0])
        month_number = int(parts[1])
    except ValueError:
        return False

    return (
        1 <= year <= 9999
        and 1 <= month_number <= 12
    )