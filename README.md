# SpendL 💰 — Personal Finance Command Center

SpendL is a personal-finance web application built with **React (Vite + TypeScript)** and **FastAPI (Python + SQLAlchemy)** with JWT authentication, expense & income tracking, receipt OCR scanning, budget guardrails, analytics charts, notifications, and Patty AI.

---

## ✨ Features

### 🔐 Authentication
- User signup, login & session persistence
- JWT-based authentication
- Password reset flow

### 💸 Expense & Income Management
- Real-time expense and income tracking
- Category tagging & payment method tracking
- **Receipt OCR**: Automatically scan and extract merchant, amount, category, and date from bill photos

### 🎯 Budget Management
- Monthly budget limits and guardrails
- Real-time spending progress and usage percentage calculation

### 📊 Analytics & Insights
- Daily, monthly, and category spending charts with Recharts
- AI-driven financial insights

### 🤖 Patty AI
- Conversational financial co-pilot grounded in your personal account data

### 🔔 Notifications & Settings
- Real-time budget alerts and reminders
- Dark / Light / System theme toggles and account controls

---

## 📁 Project Structure

```text
SpendL-gpt/
├── backend/
│   ├── app.py                # FastAPI app with CORS & security headers
│   ├── database.py           # SQLAlchemy setup (SQLite + PostgreSQL)
│   ├── dependencies.py       # Auth dependencies (JWT validation)
│   ├── models.py             # SQLAlchemy models
│   ├── schemas.py            # Pydantic schemas
│   ├── utils.py              # Helpers (month calculation, percentages)
│   ├── requirements.txt      # Python dependencies
│   ├── Procfile              # Cloud process command
│   ├── render.yaml           # Render blueprint
│   ├── .env.example          # Backend environment template
│   ├── routers/              # API route controllers
│   └── services/             # Business logic services
├── spendl/                   # Frontend React + Vite application
│   ├── package.json          # Node dependencies & scripts
│   ├── vite.config.ts        # Vite config with /api dev proxy
│   ├── vercel.json           # Vercel SPA route rewrite rules
│   ├── public/
│   │   └── _redirects        # Netlify SPA redirect rules
│   ├── .env.example          # Frontend environment template
│   └── src/                  # React components, pages & API client
└── README.md
```

---

## 🚀 Running Locally

### 1. Start the Backend API

```powershell
cd backend
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```

- API Base: `http://127.0.0.1:8000`
- Swagger Docs: `http://127.0.0.1:8000/docs`
- Health Check: `http://127.0.0.1:8000/health`

### 2. Start the Frontend App

```powershell
cd spendl
npm install
npm run dev
```

- Web App: `http://localhost:5173`

---

## 🌐 Deploying to Free Hosting Platforms

You can host SpendL 100% free using:
- **Backend API:** **Render** (Free Web Service)
- **Database:** **Neon / Supabase / Render** (Free PostgreSQL)
- **Frontend App:** **Vercel** (Free Static / SPA Hosting)

---

### Step 1: Deploy Database (Free PostgreSQL)

1. Go to [neon.tech](https://neon.tech) and sign up for a free account.
2. Click **Create Project** (e.g. `spendl-db`).
3. Copy the **Connection String** (e.g., `postgresql://username:password@ep-xyz.us-east-2.aws.neon.tech/neondb?sslmode=require`).

---

### Step 2: Deploy Backend on Render (Free)

1. Push your repository to **GitHub**.
2. Sign in to [render.com](https://render.com).
3. Click **New +** → **Web Service**.
4. Connect your GitHub repository.
5. Configure the service settings:
   - **Name:** `spendl-api`
   - **Root Directory:** `backend`
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
   - **Instance Type:** `Free`
6. Add **Environment Variables** in the Render dashboard:
   - `SECRET_KEY` = `generate-any-32-char-random-string`
   - `ALGORITHM` = `HS256`
   - `ACCESS_TOKEN_EXPIRE_MINUTES` = `1440`
   - `DATABASE_URL` = `<your-postgresql-connection-string-from-Step-1>`
   - `CORS_ORIGINS` = `http://localhost:5173` *(and add your Vercel URL once deployed)*
7. Click **Deploy Web Service**.
8. Once deployed, note your backend URL (e.g., `https://spendl-api.onrender.com`).

---

### Step 3: Deploy Frontend on Vercel (Free)

1. Sign in to [vercel.com](https://vercel.com).
2. Click **Add New…** → **Project**.
3. Import your GitHub repository.
4. In the configuration screen:
   - **Framework Preset:** `Vite`
   - **Root Directory:** Click **Edit** and select `spendl`
   - **Build Command:** `npm run build`
   - **Output Directory:** `dist`
5. Expand **Environment Variables** and add:
   - `VITE_API_URL` = `https://spendl-api.onrender.com` *(your Render backend URL from Step 2)*
6. Click **Deploy**.
7. Vercel will build and assign you a free domain (e.g., `https://spendl-app.vercel.app`).
8. *(Optional)* Go back to your Render backend environment variables and add your Vercel URL to `CORS_ORIGINS`:
   - `CORS_ORIGINS` = `http://localhost:5173,https://spendl-app.vercel.app`

