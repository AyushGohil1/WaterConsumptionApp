# 🚀 Quick Start Guide

## Current Status: ✅ READY TO TEST

Your Water Usage Calculator is fully built and ready to use!

## What's Been Built

### ✅ Backend (FastAPI)
- Authentication with hardcoded users
- CRUD operations for water usage
- Daily usage statistics and alerts
- CORS enabled for frontend communication
- **Status**: Running on http://127.0.0.1:8000

### ✅ Frontend (React + Tailwind CSS)
- Login/Signup pages (white & blue theme)
- Dashboard with charts
- Add/Edit/Delete water usage entries
- Alert system when limit exceeded
- Responsive design
- **Status**: Ready to start

### ✅ Features Implemented
1. ✅ User Authentication (hardcoded)
2. ✅ Add/Edit/Delete water usage
3. ✅ Form validation
4. ✅ Daily limit tracking (150L)
5. ✅ Visual alerts (red when exceeded)
6. ✅ Bar chart (last 14 days)
7. ✅ Line chart (trends by category)
8. ✅ Progress bar with percentage
9. ✅ Clean white/blue UI
10. ✅ Fully responsive

## 🎯 How to Test Right Now

### Terminal 1 - Backend (ALREADY RUNNING ✅)
```bash
# Backend is already running on http://127.0.0.1:8000
# You can see it in your terminal
```

### Terminal 2 - Frontend (START THIS NOW)
```bash
cd /Users/ayushgohil/WaterUsageCalc/frontend
npm start
```

The frontend will open automatically at http://localhost:3000

## 🔐 Demo Credentials

**User 1:**
- Email: `user@test.com`
- Password: `password123`

**User 2:**
- Email: `admin@test.com`
- Password: `admin123`

## 📊 Testing Checklist

Try these features:

1. **Login**
   - Go to http://localhost:3000
   - Login with `user@test.com` / `password123`

2. **Add Water Usage**
   - Click "Add Water Usage Entry"
   - Fill in: Date (today), Amount (e.g., 50), Type (Drinking)
   - Click "Add Entry"

3. **See Charts**
   - Scroll down to see Bar Chart and Line Chart
   - Add more entries for different dates to see trends

4. **Test Alert System**
   - Add multiple entries for TODAY totaling MORE than 150 liters
   - Example: Add 60L (Drinking), 50L (Cooking), 50L (Washing)
   - You'll see a RED ALERT at the top saying "Daily Limit Exceeded!"

5. **Edit/Delete**
   - Click "Edit" on any entry to modify it
   - Click "Delete" to remove an entry

6. **Try Different Usage Types**
   - Test: Drinking, Cooking, Washing, Bathing
   - Select "Others" and enter custom type (e.g., "Watering plants")

## 📸 What You'll See

### Login Page
- Clean white card with blue accents
- Demo credentials shown
- Blue gradient background

### Dashboard
- Header with user name and logout button
- Daily progress bar (green/yellow/red based on usage)
- Add entry button
- Bar chart showing last 14 days
- Line chart showing trends by category
- Table with all entries (edit/delete buttons)

### Alerts
- **Red Alert**: When you exceed 150L in a day
- **Yellow Warning**: When you reach 75% of limit
- **Green**: Normal usage

## 🗄️ Next Step: PostgreSQL

Currently using in-memory storage (data resets when backend restarts).

**When ready**, tell me and we'll set up PostgreSQL step-by-step:
1. Create database
2. Update connection string
3. Create tables
4. Test data persistence

## 🎨 UI Colors

- **Primary Blue**: #3b82f6
- **Background**: White with blue gradient
- **Text**: Dark gray (#1f2937)
- **Alerts**: Red (#ef4444), Yellow (#f59e0b), Green (#10b981)

## 🐛 Troubleshooting

**Frontend won't start?**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
npm start
```

**Backend not responding?**
```bash
# In terminal 1, press Ctrl+C, then:
cd backend
uvicorn main:app --reload
```

**Port already in use?**
```bash
# Kill process on port 3000 or 8000
lsof -ti:3000 | xargs kill -9
lsof -ti:8000 | xargs kill -9
```

## 📝 API Documentation

Visit http://127.0.0.1:8000/docs for interactive API documentation (Swagger UI)

## ✨ Demo Scenario

**Scenario: Track your water usage for a day**

1. Login as Test User
2. Add morning drinking water: 2L (Drinking)
3. Add cooking lunch: 10L (Cooking)
4. Add washing dishes: 15L (Washing)
5. Add bathing: 80L (Bathing)
6. Add more drinking: 3L (Drinking)

Total: 110L - You'll see you're at 73% of your limit (yellow warning)

7. Add washing clothes: 50L (Washing)

Total: 160L - RED ALERT! You've exceeded your limit by 10L!

---

**🎉 Everything is ready! Start the frontend and test it out!**
