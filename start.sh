#!/bin/bash
# Predictive Maintenance System - Quick Start Script (Linux/Mac)
# This script starts both backend and frontend

echo ""
echo "============================================================"
echo "     PREDICTIVE MAINTENANCE SYSTEM - QUICK START"
echo "============================================================"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
    echo "Virtual environment created."
fi

# Activate venv and install dependencies
echo ""
echo "Installing/updating Python dependencies..."
source .venv/bin/activate
pip install -q -r requirements.txt

echo ""
echo "Installing/updating Node dependencies..."
npm install -q

echo ""
echo "============================================================"
echo "Ready to start! Running both servers..."
echo "============================================================"
echo ""
echo "Backend will run on: http://localhost:5000"
echo "Frontend will run on: http://localhost:3000"
echo ""
echo "IMPORTANT: Do NOT close this window!"
echo ""
sleep 3

# Start backend in background
echo "Starting Backend API..."
.venv/bin/python backend_api.py &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start frontend
echo "Starting Frontend (React)..."
npm start

echo ""
echo "============================================================"
echo "Services stopped. Cleaning up..."
echo "============================================================"
echo ""

# Kill backend when frontend stops
kill $BACKEND_PID 2>/dev/null

echo "All services stopped."
