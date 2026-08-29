# SpendL --- Deployment & Development README

SpendL is a React/Vite + FastAPI personal-finance application with JWT
authentication, expenses, income, budgets, analytics, notifications, and
Patty AI.

## Project Structure

``` text
SpendL-gpt/
├── backend/
│   ├── app.py
│   ├── database.py
│   ├── dependencies.py
│   ├── models.py
│   ├── schemas.py
│   ├── utils.py
│   ├── requirements.txt
│   ├── routers/
│   └── services/
└── frontend/
    ├── package.json
    └── src/
```

## Local Backend

``` powershell
cd backend
python -m venv venv
.env\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app:app --reload
```

Backend: `http://127.0.0.1:8000`

Swagger: `http://127.0.0.1:8000/docs`

Create `backend/.env`:

``` env
SECRET_KEY=replace-with-a-long-random-secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
DATABASE_URL=sqlite:///./finance_tracker.db
```

## Local Frontend

``` powershell
cd frontend
npm install
npm run dev
```

Frontend: `http://localhost:5173`

Set the frontend API URL if required:

``` env
VITE_API_URL=http://127.0.0.1:8000
```

## Authentication

Login returns a JWT access token. Protected requests use:

``` text
Authorization: Bearer <access_token>
```

In Swagger, click **Authorize** and enter the Bearer token.

If authentication suddenly fails, log in again and check that
frontend/backend use the same `SECRET_KEY`.

## Modules

-   Dashboard --- financial overview, budget status, activity and
    transactions
-   Expenses --- create, edit, delete, search and filtering
-   Income --- create, edit, delete and filtering
-   Budgets --- monthly CRUD, history, spending and usage
-   Analytics --- overview, daily, monthly, categories, budget analytics
    and insights
-   Patty AI --- conversations and messages
-   Notifications --- unread/read, delete and clear
-   Settings --- profile, security, preferences and theme
-   Authentication --- signup, login, forgot password and reset password

## Date Formats

Month:

``` text
YYYY-MM
```

Example:

``` text
2026-08
```

Dates:

``` text
YYYY-MM-DD
```

Example:

``` text
2026-08-29
```

## Production Architecture

``` text
React/Vite → Vercel
                ↓ HTTPS
             FastAPI → Render
                ↓
             PostgreSQL
```

### Render Backend

Root directory:

``` text
backend
```

Build:

``` bash
pip install -r requirements.txt
```

Start:

``` bash
uvicorn app:app --host 0.0.0.0 --port $PORT
```

Production environment:

``` env
SECRET_KEY=<strong-production-secret>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
DATABASE_URL=<postgresql-connection-string>
```

Use PostgreSQL in production rather than the local SQLite file.

After deployment, verify:

``` text
https://YOUR-BACKEND-DOMAIN/docs
```

### Vercel Frontend

Set:

``` env
VITE_API_URL=https://YOUR-BACKEND-DOMAIN
```

Build:

``` bash
npm install
npm run build
```

Vite output:

``` text
dist/
```

Configure SPA fallback/rewrite so refreshing client-side routes does not
return 404.

## CORS

Allow the actual frontend origin, for example:

``` text
https://your-spendl.vercel.app
```

Keep localhost allowed only when needed for development.

## Security

Never commit real `.env` files, API keys, JWT secrets, or the local
database.

Recommended `.gitignore`:

``` gitignore
.env
.env.*
!.env.example
venv/
.venv/
node_modules/
__pycache__/
*.pyc
finance_tracker.db
dist/
```

Use HTTPS, a strong production `SECRET_KEY`, restricted CORS,
PostgreSQL, secure environment variables, and a correctly configured
password-reset/email service.

## Production Checklist

-   [ ] Backend deploys successfully
-   [ ] PostgreSQL connected
-   [ ] Production `SECRET_KEY` configured
-   [ ] CORS configured for frontend domain
-   [ ] Frontend points to production API
-   [ ] Signup works
-   [ ] Login works
-   [ ] `/me` works
-   [ ] Expenses CRUD works
-   [ ] Income CRUD works
-   [ ] Budgets CRUD works
-   [ ] Analytics work
-   [ ] Patty works
-   [ ] Notifications work
-   [ ] Password reset works
-   [ ] Frontend refresh/deep links work
-   [ ] No secrets committed to GitHub

## Troubleshooting

### Vite not recognized

``` powershell
cd frontend
npm install
npm run dev
```

### Authentication credentials error

Login again and use a fresh token:

``` text
Bearer <access_token>
```

Check that the token has not expired and that the backend `SECRET_KEY`
has not changed.

### Database errors after deployment

Check `DATABASE_URL` and confirm the PostgreSQL service is reachable
from the backend.

## Status

The application is designed for separate production hosting:

**Frontend:** Vercel\
**Backend:** Render\
**Database:** PostgreSQL
