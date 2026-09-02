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

## 🌐 100% Free Deployment Options

SpendL supports multiple **100% free** hosting architectures:

---

### 🌟 Option 1: All-in-One Vercel Deployment (Recommended - Easiest & 0 CORS)
Deploy both the **React Frontend AND FastAPI Backend** together in a single Vercel project!

1. Push your repository to **GitHub**: `https://github.com/parth-thepale/SpendL`.
2. Go to **[vercel.com/new](https://vercel.com/new)** and import your repository.
3. Keep the root directory as `.` (root).
4. Click **Deploy**.
5. Vercel will automatically build the Vite frontend (`spendl/`) and serverless Python backend (`api/index.py`).
6. Your app is live at `https://<your-project>.vercel.app` with zero CORS setup required!

---

### 🚀 Option 2: Koyeb (Free Python / Docker Web Service)
Koyeb offers a fast free tier for Docker / Python backends:

1. Sign up at **[koyeb.com](https://www.koyeb.com/)**.
2. Click **Create Service** → **GitHub**.
3. Select `parth-thepale/SpendL`.
4. Choose **Dockerfile** (or **Buildpack** with root directory `backend`).
5. Set port to `8000`.
6. Add environment variables:
   - `SECRET_KEY` = `spendl-secure-prod-key-32-chars-long`
   - `DATABASE_URL` = `<your-free-neon-postgres-url>`
7. Click **Deploy**.

---

### ⚡ Option 3: Render (Free Web Service)
1. Sign up at **[render.com](https://render.com/)**.
2. Click **New +** → **Web Service** and link your repo `parth-thepale/SpendL`.
3. Set:
   - **Root Directory:** `backend`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
   - **Instance Type:** `Free`
4. Add environment variables:
   - `SECRET_KEY` = `spendl-secure-prod-key-32-chars-long`
   - `DATABASE_URL` = `<your-free-neon-postgres-url>`
5. Click **Deploy**.

---

### 🤗 Option 4: Hugging Face Spaces (Free Docker 2 vCPU 16GB RAM)
1. Go to **[huggingface.co/spaces](https://huggingface.co/spaces)** and create a new Space.
2. Select **Docker** as the Space SDK.
3. Push or connect your GitHub repository.
4. Your API will run 24/7 without sleeping for free.

---

### 🗄️ Free Database: Neon Serverless PostgreSQL
1. Sign up for free at **[neon.tech](https://neon.tech)**.
2. Click **Create Project** (e.g. `spendl-db`).
3. Copy your connection URI (`postgresql://user:pass@ep-xyz.aws.neon.tech/neondb?sslmode=require`).
4. Paste it into the `DATABASE_URL` environment variable on your backend host.


