@echo off
echo ===========================================
echo  Starting AI Psychological Profiling System
echo ===========================================
cd /d "%~dp0"

REM Use FULL PATH to venv Python - never depends on PATH or activate.bat
set "VENV_PY=%~dp0venv\Scripts\python.exe"

if not exist "%VENV_PY%" (
    echo ERROR: venv not found! Run FIX_AND_START.bat first.
    pause
    exit /b 1
)

echo [1/2] Starting Backend Server (Port 8001)...
set "PYTHONPATH=%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8

start "Backend - AI Profiling" cmd /k "cd /d "%~dp0" && set PYTHONUTF8=1 && set PYTHONIOENCODING=utf-8 && set PYTHONPATH=%~dp0 && "%~dp0venv\Scripts\python.exe" -m uvicorn backend.main:app --host 127.0.0.1 --port 8001 --reload"

echo [2/2] Starting Frontend Client (Port 3000)...
cd /d "%~dp0frontend"
if not exist "node_modules" (
    echo Installing frontend dependencies...
    call npm install --legacy-peer-deps
)
start "Frontend - AI Profiling" cmd /k "cd /d "%~dp0frontend" && npm start"
cd /d "%~dp0"

echo.
echo System started!
echo Backend:  http://localhost:8001
echo API Docs: http://localhost:8001/docs
echo Frontend: http://localhost:3000
echo.
echo Wait ~15 seconds for both servers to fully start.
echo.
pause
