#!/bin/bash
echo "Starting CounterLook Backend and Frontend..."

# Start backend in background
cd backend && python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload &
BACKEND_PID=$!
cd ..

sleep 2

# Start frontend
npm run dev &
FRONTEND_PID=$!

echo "======================================================="
echo "CounterLook Demo Environment Running:"
echo "Backend:  http://127.0.0.1:8000"
echo "Frontend: http://localhost:3000"
echo "======================================================="

trap "kill $BACKEND_PID $FRONTEND_PID" EXIT
wait
