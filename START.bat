@echo off
REM Predictive Maintenance System - Quick Start Script (Windows)
REM This script starts both backend and frontend

echo.
echo ============================================================
echo     PREDICTIVE MAINTENANCE SYSTEM - QUICK START
echo ============================================================
echo.

REM Check if .venv exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    echo Virtual environment created.
)

REM Activate venv and install dependencies
echo.
echo Installing/updating Python dependencies...
call .venv\Scripts\activate.bat
pip install -q -r requirements.txt

echo.
echo Installing/updating Node dependencies...
call npm install -q

echo.
echo ============================================================
echo Ready to start! Running both servers...
echo ============================================================
echo.
echo Backend will run on: http://localhost:5000
echo Frontend will run on: http://localhost:3000
echo.
echo IMPORTANT: Do NOT close this window!
echo.
timeout /t 3 /nobreak

REM Start backend in background
echo Starting Backend API...
start "Predictive Maintenance - Backend (Flask)" .venv\Scripts\python.exe backend_api.py

REM Wait for backend to start
timeout /t 3 /nobreak

REM Start frontend
echo Starting Frontend (React)...
start "Predictive Maintenance - Frontend (React)" cmd /k npm start

echo.
echo ============================================================
echo Both services are starting...
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo ============================================================
echo.
pause
