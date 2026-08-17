@echo off
echo Starting CounterLook Backend and Frontend...

start "CounterLook Backend" cmd /k "cd backend && python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload"
timeout /t 2 /nobreak > nul

start "CounterLook Frontend" cmd /k "npm run dev"

echo.
echo =======================================================
echo CounterLook Demo Environment Running:
echo Backend:  http://127.0.0.1:8000
echo Frontend: http://localhost:3000
echo =======================================================
echo.
pause
