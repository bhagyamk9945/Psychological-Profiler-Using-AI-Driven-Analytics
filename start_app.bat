@echo off
echo ========================================
echo  Multimodal AI Profiling System
echo  Starting Backend and Frontend
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install backend dependencies if needed
echo Checking backend dependencies...
python -m pip install -q -r backend\requirements.txt

REM Start backend in new window
echo Starting FastAPI backend on port 8001...
set "PYTHONPATH=%~dp0backend;%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
start "Backend Server" cmd /k "set PYTHONUTF8=1 && set PYTHONIOENCODING=utf-8 && venv\Scripts\activate.bat && uvicorn backend.main:app --reload --host 0.0.0.0 --port 8001"

REM Wait a bit for backend to start
timeout /t 3 /nobreak > nul

REM Start frontend in new window
echo Starting React frontend on port 3000...
start "Frontend Server" cmd /k "cd frontend && npm start"

echo.
echo ========================================
echo  Servers Starting...
echo  Backend: http://localhost:8001
echo  API Docs: http://localhost:8001/docs
echo  Frontend: http://localhost:3000
echo ========================================
echo.
echo Press any key to stop all servers...
pause > nul

REM Kill servers on exit
taskkill /FI "WindowTitle eq Backend Server*" /T /F
taskkill /FI "WindowTitle eq Frontend Server*" /T /F
