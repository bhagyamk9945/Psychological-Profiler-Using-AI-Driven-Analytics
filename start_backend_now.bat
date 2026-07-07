@echo off
echo ========================================
echo Starting Backend Server (Fast Mode)
echo ========================================
echo.

cd /d "%~dp0"

echo Checking Python...
if not exist venv\Scripts\python.exe (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

echo Starting server on http://127.0.0.1:8000
echo Press Ctrl+C to stop
echo.

set "PYTHONPATH=%~dp0backend;%~dp0"
venv\Scripts\python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
