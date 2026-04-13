## EsJare HomeCare MVP — Full Setup & Run Guide

This guide walks you step-by-step through setting up, running, and troubleshooting your full EsJare HomeCare MVP system (Frontend + Backend).

## 1. SYSTEM OVERVIEW

The project has two parts:

## Backend (FastAPI)

Handles login, register, booking, caregiver assignment

## Frontend (Expo React Native)

Mobile/web app UI

## 2. REQUIREMENTS (INSTALL FIRST)

✔ Install these tools:

1. Python (3.10+)

Check:
python --version

2. Node.js (18+ recommended)

Check:
node -v

3. npm or npx

Check:
npm -v

4. Expo CLI (optional but helpful)
   npm install -g expo-cli

## 3. BACKEND SETUP (FastAPI)

Step 1 — Go to backend folder
cd esjarehomecare_backend

Step 2 — Create virtual environment
python -m venv venv

Step 3 — Activate environment
PowerShell:
venv\Scripts\Activate.ps1

CMD:
venv\Scripts\activate.bat

Step 4 — Install dependencies
pip install fastapi uvicorn

Step 5 — Run backend server
python -m uvicorn main:app --reload

Step 6 — Test backend

Open browser:
http://127.0.0.1:8000/docs

You should see Swagger UI

## 4. FRONTEND SETUP (Expo)

Step 1 — Go to frontend folder
cd esjarehomecare_frontend

Step 2 — Install dependencies
npm install

Step 3 — Install AsyncStorage
npx expo install @react-native-async-storage/async-storage

Step 4 — Start app
npx expo start

Step 5 — Run app

Choose one:
Press w → Web
Scan QR → Phone (Expo Go)
Press a → Android emulator

## 5. CONNECT FRONTEND TO BACKEND

❗IMPORTANT

Do NOT use:
http://127.0.0.1:8000

for mobile.

✔ Find your computer IP
ipconfig

Example:

192.168.1.20
✔ Update frontend API

In the frontend files:
const API = "http://192.168.1.20:8000";

## 6. LOGIN SESSION STORAGE

--Save user after login
await AsyncStorage.setItem("user", JSON.stringify(user));
--Get user
const user = await AsyncStorage.getItem("user");
--Logout
await AsyncStorage.removeItem("user");

## 7. APPLICATION FLOW

App opens
↓
index.tsx checks user session
↓
If logged in → Home
If not → Login
↓
Login/Register
↓
Home page
↓
Book care
↓
Backend assigns caregiver

## 8. COMMON ERRORS & FIXES

Error: uvicorn not recognized
Fix:
pip install uvicorn
python -m uvicorn main:app --reload

Error: 404 Not Found
Fix:
Check endpoint name
Check API URL
Check backend running

Error: Cannot read property 'id'
Fix:
if (!user) return;

Error: Axios 404
Fix:

Use correct IP (NOT localhost)
Match backend routes
Error: Frontend not hitting backend
Fix:
Ensure same WiFi
Use IP instead of 127.0.0.1

## 9. BEST PRACTICES

--Always use virtual environment
--Use npx expo install (not npm install for Expo libs)
--Restart Expo with -c when issues happen
--Keep backend running before frontend

## 10. HOW TO RUN EVERYTHING (QUICK)

Terminal 1 (Backend)
cd esjarehomecare_backend
venv\Scripts\activate
python -m uvicorn main:app --reload

Terminal 2 (Frontend)
cd esjarehomecare_frontend
npx expo start
