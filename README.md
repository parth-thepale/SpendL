# SpendL 💰

> A modern personal finance management application built to help users track, understand, and manage their money.

SpendL combines expense and income tracking, monthly budgeting, financial analytics, notifications, and an AI-powered financial assistant called **Patty** into one unified experience.

---

## ✨ Features

### 🔐 Authentication
- User signup
- Secure login
- JWT-based authentication
- Current user profile
- Forgot password
- Password reset

### 💸 Expense Management
- Add expenses
- Edit expenses
- Delete expenses
- View expense history
- Category-based tracking
- Payment method support

### 💵 Income Management
- Add income
- Edit income
- Delete income
- Track income sources
- View income history

### 🎯 Budget Management
- Create monthly budgets
- Update budgets
- Delete budgets
- Monthly budget history
- Spending progress
- Remaining budget calculation
- Budget usage percentage

### 📊 Analytics
- Financial overview
- Daily spending
- Monthly spending
- Category spending
- Budget analytics
- Spending trends
- Financial insights

### 🤖 Patty AI
Patty is SpendL's intelligent financial assistant.

Users can interact with Patty to:
- Ask questions about their finances
- Understand spending patterns
- Discuss budgets
- Explore financial analytics
- Get personalized financial insights

### 🔔 Notifications
- View notifications
- Unread notification count
- Mark notifications as read
- Mark all as read
- Delete notifications

### ⚙️ Settings
- Profile management
- Security settings
- Password management
- User preferences
- Theme preferences

---

## 🎨 UI / UX

SpendL uses a premium fintech-inspired interface focused on:

- Modern glassmorphism
- Claymorphism-inspired controls
- Soft shadows and depth
- Cyan/teal primary accents
- Spacious layouts
- Data-rich but calm dashboards
- Responsive design
- Smooth interactions and transitions
- Patty AI-focused experience

The application is designed for both desktop and mobile experiences.

---

## 🛠️ Tech Stack

### Frontend

- React
- TypeScript
- Vite
- Axios
- Lucide React
- Recharts

### Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- JWT
- bcrypt

### Database

- SQLite for local development
- PostgreSQL recommended for production

---

## 📁 Project Structure

```text
SpendL/
│
├── backend/
│   ├── routers/
│   ├── services/
│   ├── app.py
│   ├── database.py
│   ├── dependencies.py
│   ├── models.py
│   ├── schemas.py
│   ├── utils.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   ├── components/
│   │   ├── pages/
│   │   └── ...
│   ├── package.json
│   └── ...
│
├── README.md
└── .gitignore
