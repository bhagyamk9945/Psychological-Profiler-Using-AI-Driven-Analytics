@echo off
echo ==================================================
echo   AI PSYCHOLOGICAL PROFILING SYSTEM - FIX & START
echo ==================================================
cd /d "%~dp0"

REM ---- Use FULL PATH to venv python - never relies on PATH ----
set "VENV_PY=%~dp0venv\Scripts\python.exe"
set "VENV_PIP=%~dp0venv\Scripts\pip.exe"

echo.
echo [Step 1/4] Checking virtual environment...
if not exist "%VENV_PY%" (
    echo Creating virtual environment...
    python -m venv venv
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: Could not create venv. Install Python 3.8+ first.
        pause
        exit /b 1
    )
    echo Virtual environment created.
) else (
    echo  OK: Virtual environment found.
)

echo.
echo [Step 2/4] Installing required packages into venv...
"%VENV_PY%" -m pip install --upgrade pip --quiet
"%VENV_PY%" -m pip install --quiet ^
    "fastapi<0.99.0" ^
    "uvicorn<0.20.0" ^
    "sqlalchemy" ^
    "pydantic<2.0.0" ^
    "bcrypt<4.0.0" ^
    "passlib[bcrypt]" ^
    "python-jose[cryptography]" ^
    "python-multipart" ^
    "email-validator" ^
    "numpy" ^
    "scikit-learn" ^
    "nltk" ^
    "textblob" ^
    "reportlab" ^
    "python-dotenv" ^
    "pillow"

if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Package installation failed. Check your internet connection.
    pause
    exit /b 1
)
echo  OK: All packages installed.

echo.
echo [Step 3/4] Starting Backend Server on port 8001...
set "PYTHONPATH=%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8

start "Backend - AI Profiling (Port 8001)" cmd /k "cd /d "%~dp0" && set PYTHONUTF8=1 && set PYTHONIOENCODING=utf-8 && set PYTHONPATH=%~dp0 && "%~dp0venv\Scripts\python.exe" -m uvicorn backend.main:app --host 127.0.0.1 --port 8001 --reload"

echo  OK: Backend window opened. Wait ~5 seconds for it to start.
timeout /t 5 /nobreak >nul

echo.
echo [Step 4/4] Starting Frontend on port 3000...
cd /d "%~dp0frontend"
if not exist "node_modules" (
    echo Installing frontend dependencies (first time - may take 2-3 minutes)...
    call npm install --legacy-peer-deps
)
start "Frontend - AI Profiling (Port 3000)" cmd /k "cd /d "%~dp0frontend" && npm start"
cd /d "%~dp0"

echo.
echo ==================================================
echo   SYSTEM STARTING!
echo   Backend:  http://localhost:8001
echo   API Docs: http://localhost:8001/docs
echo   Frontend: http://localhost:3000
echo.
echo   Wait ~15 seconds then open: http://localhost:3000
echo ==================================================
pause
