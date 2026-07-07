@echo off
echo ========================================
echo  Multimodal AI Profiling System
echo  FAST START (No dependency check)
echo ========================================
echo.

REM Activate virtual environment
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
) else (
    echo ERROR: Virtual environment not found!
    echo Please run: setup.bat first
    pause
    exit
)

REM Start backend in new window
echo Starting FastAPI backend on port 8000...
set "PYTHONPATH=%~dp0backend;%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
start "Backend Server" cmd /k "venv\Scripts\activate.bat && uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000"

REM Wait a bit for backend to start
timeout /t 2 /nobreak > nul

REM Start frontend in new window
echo Starting React frontend on port 3000...
start "Frontend Server" cmd /k "cd frontend && npm start"

echo.
echo ========================================
echo  Servers Starting...
echo  Backend: http://localhost:8000
echo  API Docs: http://localhost:8000/docs
echo  Frontend: http://localhost:3000
echo ========================================
echo.
echo Press any key to stop all servers...
pause > nul

REM Kill servers on exit
taskkill /FI "WindowTitle eq Backend Server*" /T /F
taskkill /FI "WindowTitle eq Frontend Server*" /T /F
