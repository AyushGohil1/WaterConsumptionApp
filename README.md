# Water Usage Calculator

A full-stack web application for tracking daily water consumption with analytics, alerts, and usage limits.

## 📋 Project Overview

The Water Usage Calculator helps users monitor their daily water consumption across different activities (drinking, cooking, washing, bathing, etc.). The application provides real-time analytics, visual charts, and alerts when users exceed their daily water limit.

## 🛠 Tech Stack

### Frontend
- **React.js** - UI framework
- **Tailwind CSS** - Styling and responsive design
- **Recharts** - Data visualization (bar charts & line charts)
- **React Router** - Navigation
- **Axios** - API communication

### Backend
- **Python 3.10+** - Programming language
- **FastAPI** - Web framework
- **Pydantic** - Data validation
- **SQLAlchemy** - ORM (PostgreSQL support ready)
- **python-jose** - JWT token authentication
- **Uvicorn** - ASGI server

### Database
- **In-memory storage** (current) - For development
- **PostgreSQL** - Production-ready (setup instructions below)

## ✨ Features

### Core Functionality
- ✅ User authentication (hardcoded demo accounts)
- ✅ Add, edit, delete water usage entries
- ✅ Multiple usage types (Drinking, Cooking, Washing, Bathing, Others)
- ✅ Custom usage type support
- ✅ Form validation (positive amounts, required fields)
- ✅ Daily water usage limit (150L)
- ✅ Visual alert system when limit exceeded
- ✅ Real-time usage tracking

### Analytics & Visualization
- ✅ Daily progress bar with percentage
- ✅ Bar chart showing last 14 days usage
- ✅ Line chart showing usage trends by category
- ✅ Daily statistics (used, remaining, exceeded)
- ✅ Warning alerts at 75% usage threshold

### UI/UX
- ✅ Clean white and blue theme
- ✅ Fully responsive (mobile + desktop)
- ✅ Smooth transitions and animations
- ✅ Easy-to-read fonts and spacing
- ✅ Intuitive navigation

## 🚀 Setup Instructions

### Prerequisites
- **Node.js** (v14 or higher)
- **Python 3.10+**
- **pip** (Python package manager)
- **npm** (Node package manager)

### Backend Setup

1. **Navigate to backend folder:**
   ```bash
   cd backend
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the backend server:**
   ```bash
   uvicorn main:app --reload
   ```

   The backend will run on `http://127.0.0.1:8000`
   
   - API documentation: `http://127.0.0.1:8000/docs` (Swagger UI)
   - Alternative docs: `http://127.0.0.1:8000/redoc`

### Frontend Setup

1. **Navigate to frontend folder:**
   ```bash
   cd frontend
   ```

2. **Install Node dependencies:**
   ```bash
   npm install
   ```

3. **Start the React development server:**
   ```bash
   npm start
   ```

   The frontend will run on `http://localhost:3000`

### Running the Application

1. **Start backend** (Terminal 1):
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

2. **Start frontend** (Terminal 2):
   ```bash
   cd frontend
   npm start
   ```

3. **Open browser** and navigate to `http://localhost:3000`

4. **Login with demo credentials:**
   - Email: `user@test.com` | Password: `password123`
   - Email: `admin@test.com` | Password: `admin123`

## 📊 Usage Guide

### Adding Water Usage Entry
1. Click "Add Water Usage Entry" button
2. Fill in the form:
   - **Date**: Select the date
   - **Amount**: Enter water amount in liters (must be positive)
   - **Usage Type**: Select from dropdown (Drinking, Cooking, Washing, Bathing, Others)
   - **Custom Type**: If "Others" is selected, specify custom usage type
3. Click "Add Entry"

### Editing Entry
1. Find the entry in the table
2. Click "Edit" button
3. Update the fields
4. Click "Update Entry"

### Deleting Entry
1. Find the entry in the table
2. Click "Delete" button
3. Confirm deletion

### Viewing Analytics
- **Daily Progress**: Shows today's usage vs. limit with visual progress bar
- **Bar Chart**: Displays last 14 days total water usage
- **Line Chart**: Shows usage trends by category over time

### Understanding Alerts
- **Green**: Usage below 75% of daily limit
- **Yellow Warning**: Usage between 75-100% of daily limit
- **Red Alert**: Usage exceeded daily limit (150L)

## 🗂 Project Structure

```
WaterUsageCalc/
├── backend/
│   ├── main.py                 # FastAPI application entry point
│   ├── requirements.txt        # Python dependencies
│   ├── models/
│   │   ├── database.py         # Database configuration
│   │   └── models.py           # SQLAlchemy models
│   ├── schemas/
│   │   ├── auth.py             # Authentication schemas
│   │   └── water_usage.py      # Water usage schemas
│   ├── routes/
│   │   ├── auth.py             # Authentication endpoints
│   │   └── water_usage.py      # Water usage CRUD endpoints
│   └── utils/
│       └── auth.py             # Authentication utilities
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── DailyProgress.js       # Daily usage progress bar
│   │   │   ├── WaterUsageChart.js     # Charts component
│   │   │   ├── WaterUsageForm.js      # Add/Edit form
│   │   │   └── WaterUsageTable.js     # Data table
│   │   ├── contexts/
│   │   │   └── AuthContext.js         # Authentication context
│   │   ├── pages/
│   │   │   ├── Dashboard.js           # Main dashboard
│   │   │   ├── Login.js               # Login page
│   │   │   └── Signup.js              # Signup page
│   │   ├── utils/
│   │   │   └── api.js                 # API client
│   │   ├── App.js                     # Main app component
│   │   └── index.js                   # React entry point
│   ├── package.json
│   └── tailwind.config.js
│
└── README.md
```

## 🗄 PostgreSQL Setup (Optional)

### Step 1: Install PostgreSQL
```bash
# macOS
brew install postgresql

# Start PostgreSQL service
brew services start postgresql
```

### Step 2: Create Database
```bash
# Access PostgreSQL shell
psql postgres

# Create database and user
CREATE DATABASE water_usage_db;
CREATE USER water_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE water_usage_db TO water_user;
\q
```

### Step 3: Update Backend Configuration
In `backend/models/database.py`, replace the DATABASE_URL:
```python
DATABASE_URL = "postgresql://water_user:your_password@localhost:5432/water_usage_db"
```

### Step 4: Create Tables
```bash
cd backend
python -c "from models.database import Base, engine; Base.metadata.create_all(bind=engine)"
```

## 🔒 Authentication

The application uses JWT token-based authentication with hardcoded demo accounts for testing purposes.

**Demo Accounts:**
- User: `user@test.com` / `password123`
- Admin: `admin@test.com` / `admin123`

**⚠️ Security Notice:** This is a demo application. See [SECURITY.md](SECURITY.md) for important security information before deploying to production.

**Note:** Signup is disabled for this demo. In production, you would integrate with a proper user registration system and database.

## ⚠️ Assumptions and Limitations

### Assumptions
- Daily water limit is set to 150 liters
- Users track their own water usage honestly
- Data is stored per user (multi-user support)
- Dates are in local timezone
- Water amounts are in liters

### Current Limitations
- **In-memory storage**: Data is lost when backend restarts (use PostgreSQL for persistence)
- **Hardcoded authentication**: Demo accounts only, no real user registration
- **No user profiles**: Cannot customize daily limits per user
- **No data export**: Cannot export usage data to CSV/PDF
- **No notifications**: No email/SMS alerts for exceeded limits
- **Basic security**: No advanced security features (rate limiting, etc.)

### Future Enhancements
- PostgreSQL integration for data persistence
- User profile customization (custom daily limits)
- Data export functionality (CSV, PDF)
- Email/SMS notifications
- Historical comparisons (week-over-week, month-over-month)
- Water-saving tips and recommendations
- Multiple household members tracking
- Integration with smart water meters

## 📝 API Documentation

### Authentication Endpoints

#### POST /auth/login
Login with credentials
```json
{
  "email": "user@test.com",
  "password": "password123"
}
```

#### POST /auth/signup
Signup (currently disabled, returns demo account info)

### Water Usage Endpoints

#### GET /water-usage/
Get all water usage entries for current user

#### POST /water-usage/
Create new water usage entry
```json
{
  "date": "2026-01-31",
  "amount": 25.5,
  "usage_type": "Drinking",
  "custom_type": null
}
```

#### PUT /water-usage/{id}
Update water usage entry

#### DELETE /water-usage/{id}
Delete water usage entry

#### GET /water-usage/stats/daily-total
Get daily total usage and statistics

## 🎨 Design Decisions

### Color Scheme
- **Primary Blue (#3b82f6)**: Trust, water, calmness
- **White Background**: Clean, professional
- **Red Alerts (#ef4444)**: Urgent warnings
- **Green Success (#10b981)**: Positive feedback
- **Yellow Warnings (#f59e0b)**: Caution

### UX Principles
- **Progressive disclosure**: Show form only when needed
- **Immediate feedback**: Real-time validation and updates
- **Clear hierarchy**: Important information (alerts) at top
- **Consistent spacing**: 4px/8px grid system (Tailwind)
- **Mobile-first**: Responsive from smallest screens

## 🧪 Testing

### Manual Testing Checklist
- [ ] Login with demo accounts
- [ ] Add water usage entry
- [ ] Edit existing entry
- [ ] Delete entry
- [ ] View charts with data
- [ ] Exceed daily limit (add entries totaling >150L for one day)
- [ ] Check alert appears when limit exceeded
- [ ] Test form validation (negative amounts, empty fields)
- [ ] Test responsive design on mobile
- [ ] Logout functionality

## 📄 License

This project is created as an assignment submission. All rights reserved.

## 👤 Author

Created for Water Usage Calculator Assignment
Deadline: February 1, 2026

---

**Note:** This application is a demonstration project with hardcoded authentication. For production use, implement proper user management, database persistence, and security measures.
