@echo off
echo ========================================
echo  Backend Server - AI Psychological Profiling
echo  RUNNING ON PORT: 8001
echo ========================================
cd /d "%~dp0"

REM Use full path to venv Python - never fails due to PATH issues
set "VENV_PY=%~dp0venv\Scripts\python.exe"

if not exist "%VENV_PY%" (
    echo ERROR: Virtual environment not found!
    echo Please run FIX_AND_START.bat first.
    pause
    exit /b 1
)

REM Kill anything already on port 8001
echo Checking port 8001...
for /f "tokens=5" %%a in ('netstat -aon 2^>nul ^| findstr ":8001 " ^| findstr LISTENING') do (
    echo Killing PID %%a on port 8001...
    taskkill /F /PID %%a 2>nul
)

echo.
echo Starting FastAPI backend on PORT 8001...
echo URL:      http://localhost:8001
echo API Docs: http://localhost:8001/docs
echo Press Ctrl+C to stop.
echo.

set "PYTHONPATH=%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8

"%VENV_PY%" -m uvicorn backend.main:app --host 0.0.0.0 --port 8001 --reload

echo.
echo Backend stopped.
pause
