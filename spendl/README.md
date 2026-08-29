# SpendL Premium Frontend

Premium SpendL React/Vite frontend wired to the completed FastAPI backend.

## Run

```powershell
npm install
npm run dev
```

The app expects the backend at:

`http://127.0.0.1:8000/api`

Override it with `VITE_API_URL` in `.env` if needed.

## Functional modules

- Authentication: signup, login, current-user session, forgot password, reset password.
- Dashboard: live balance, income, expenses, monthly budget and recent transactions.
- Expenses: create, list, search/category filter, edit and delete.
- Income: create, list, search/source filter, edit and delete.
- Budgets: create, monthly summary, edit, delete and history.
- Analytics: live overview, daily trend, category breakdown, monthly spending and insights.
- Patty AI: conversations, history, messages, new chat, clear, delete and attachment metadata.
- Notifications: unread count, mark read, mark all read, delete and clear all.
- Settings: profile update, password change, theme preference, notification preference and account deletion.

## Backend contract notes

The frontend is aligned with the supplied FastAPI routes. In particular:

- Expenses and income updates use `PATCH`.
- Notifications use `PATCH` for read actions.
- Users use `PATCH /users/me` and `POST /users/me/change-password`.
- Patty uses `/patty/conversations` and `/patty/message`.
- Expense payment field is `payment_method`.
- Budget summaries use `spending` and `usage_percentage`.

Attachment selection is passed to Patty as attachment metadata because the supplied backend schema accepts the metadata but does not currently upload/process file bytes.
