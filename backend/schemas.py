from __future__ import annotations

from datetime import date as Date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------------------------------------------------------------------------
# Authentication
# ---------------------------------------------------------------------------

class SignupRequest(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=120,
    )
    email: EmailStr
    password: str = Field(
        min_length=8,
        max_length=128,
    )


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(
        min_length=1,
        max_length=128,
    )


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str = Field(
        min_length=20,
        max_length=200,
    )
    new_password: str = Field(
        min_length=8,
        max_length=128,
    )


class ChangePasswordRequest(BaseModel):
    current_password: str = Field(
        min_length=1,
        max_length=128,
    )
    new_password: str = Field(
        min_length=8,
        max_length=128,
    )


# ---------------------------------------------------------------------------
# Users
# ---------------------------------------------------------------------------

class UserResponse(ORMModel):
    id: int
    name: str
    email: EmailStr
    created_at: datetime


class UserUpdateRequest(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=120,
    )
    email: EmailStr | None = None


# ---------------------------------------------------------------------------
# Expenses
# ---------------------------------------------------------------------------

class ExpenseCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=160,
    )
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    category: str = Field(
        min_length=1,
        max_length=80,
    )
    date: Date
    payment_method: str = Field(
        min_length=1,
        max_length=80,
    )
    notes: str | None = Field(
        default=None,
        max_length=5000,
    )


class ExpenseUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=160,
    )
    amount: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    category: str | None = Field(
        default=None,
        min_length=1,
        max_length=80,
    )
    date: Date | None = None
    payment_method: str | None = Field(
        default=None,
        min_length=1,
        max_length=80,
    )
    notes: str | None = Field(
        default=None,
        max_length=5000,
    )


class ExpenseResponse(ORMModel):
    id: int
    name: str
    amount: Decimal
    category: str
    date: Date
    payment_method: str
    notes: str | None
    created_at: datetime


# ---------------------------------------------------------------------------
# Income
# ---------------------------------------------------------------------------

class IncomeCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=160,
    )
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    source: str = Field(
        min_length=1,
        max_length=80,
    )
    date: Date
    notes: str | None = Field(
        default=None,
        max_length=5000,
    )


class IncomeUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=160,
    )
    amount: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    source: str | None = Field(
        default=None,
        min_length=1,
        max_length=80,
    )
    date: Date | None = None
    notes: str | None = Field(
        default=None,
        max_length=5000,
    )


class IncomeResponse(ORMModel):
    id: int
    name: str
    amount: Decimal
    source: str
    date: Date
    notes: str | None
    created_at: datetime


# ---------------------------------------------------------------------------
# Recurring transactions
# ---------------------------------------------------------------------------

class RecurringTransactionCreate(BaseModel):
    transaction_type: str = Field(pattern=r"^(expense|income)$")
    name: str = Field(min_length=1, max_length=160)
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    category_or_source: str = Field(min_length=1, max_length=80)
    payment_method: str | None = Field(default=None, max_length=80)
    notes: str | None = Field(default=None, max_length=5000)
    frequency: str = Field(pattern=r"^(weekly|monthly)$")
    start_date: Date


class RecurringTransactionUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=160)
    amount: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)
    category_or_source: str | None = Field(default=None, min_length=1, max_length=80)
    payment_method: str | None = Field(default=None, max_length=80)
    notes: str | None = Field(default=None, max_length=5000)
    frequency: str | None = Field(default=None, pattern=r"^(weekly|monthly)$")
    next_due_date: Date | None = None
    is_active: bool | None = None


class RecurringTransactionResponse(ORMModel):
    id: int
    transaction_type: str
    name: str
    amount: Decimal
    category_or_source: str
    payment_method: str | None
    notes: str | None
    frequency: str
    next_due_date: Date
    is_active: bool
    created_at: datetime


# ---------------------------------------------------------------------------
# Budgets
# ---------------------------------------------------------------------------

class BudgetCreate(BaseModel):
    month: str = Field(
        pattern=r"^\d{4}-(0[1-9]|1[0-2])$"
    )
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
    )


class BudgetUpdate(BaseModel):
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
    )


class BudgetResponse(ORMModel):
    id: int
    month: str
    amount: Decimal
    created_at: datetime
    updated_at: datetime


class BudgetSummary(BaseModel):
    month: str
    budget: Decimal
    spending: Decimal
    remaining: Decimal
    usage_percentage: Decimal
    is_over_budget: bool


# ---------------------------------------------------------------------------
# Notifications
# ---------------------------------------------------------------------------

class NotificationResponse(ORMModel):
    id: int
    title: str
    message: str
    type: str
    is_read: bool
    created_at: datetime


class UnreadNotificationCount(BaseModel):
    count: int


# ---------------------------------------------------------------------------
# Patty AI
# ---------------------------------------------------------------------------

class PattyMessageRequest(BaseModel):
    conversation_id: str | None = Field(
        default=None,
        max_length=36,
    )
    message: str = Field(
        min_length=1,
        max_length=10000,
    )
    attachment_name: str | None = Field(
        default=None,
        max_length=255,
    )
    attachment_type: str | None = Field(
        default=None,
        max_length=100,
    )


class PattyMessageResponseItem(ORMModel):
    id: str
    role: str
    content: str
    created_at: datetime


class PattyMessageResponse(BaseModel):
    conversation_id: str
    message: PattyMessageResponseItem


class PattyConversationResponse(ORMModel):
    id: str
    title: str
    created_at: datetime
    updated_at: datetime


class PattyHistoryMessage(ORMModel):
    id: str
    role: str
    content: str
    created_at: datetime


class PattyHistoryResponse(ORMModel):
    id: str
    title: str
    created_at: datetime
    updated_at: datetime
    messages: list[PattyHistoryMessage]


# ---------------------------------------------------------------------------
# Dashboard
# ---------------------------------------------------------------------------

class DashboardRecentTransaction(BaseModel):
    id: int
    type: str
    name: str
    amount: Decimal
    category_or_source: str
    date: Date
    payment_method: str | None


class DashboardResponse(BaseModel):
    total_balance: Decimal
    total_income: Decimal
    total_expenses: Decimal
    monthly_spending: Decimal
    monthly_budget: Decimal
    remaining_monthly_budget: Decimal
    budget_usage_percentage: Decimal
    recent_transactions: list[DashboardRecentTransaction]


# ---------------------------------------------------------------------------
# Analytics
# ---------------------------------------------------------------------------

class CategoryAnalytics(BaseModel):
    category: str
    amount: Decimal
    percentage: Decimal


class DailyAnalytics(BaseModel):
    date: Date
    spending: Decimal
    income: Decimal


class MonthlyAnalytics(BaseModel):
    month: str
    amount: Decimal


class AnalyticsOverview(BaseModel):
    total_spending: Decimal
    total_income: Decimal
    number_of_transactions: int
    average_expense: Decimal
    largest_expense: Decimal


class BudgetAnalytics(BaseModel):
    month: str
    budget: Decimal
    actual_spending: Decimal
    remaining: Decimal
    usage_percentage: Decimal
    is_over_budget: bool


class InsightResponse(BaseModel):
    type: str
    title: str
    message: str
