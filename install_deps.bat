@echo off
echo ============================================
echo  Installing AI Psychological Profiling Deps
echo ============================================
cd /d "%~dp0"

set "VENV_PY=%~dp0venv\Scripts\python.exe"

REM Create venv if it doesn't exist
if not exist "%VENV_PY%" (
    echo Creating virtual environment...
    python -m venv venv
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: Could not create venv.
        echo Make sure Python 3.8+ is installed.
        pause
        exit /b 1
    )
    echo Virtual environment created.
)

echo.
echo Installing/updating packages using venv Python...
"%VENV_PY%" -m pip install --upgrade pip
"%VENV_PY%" -m pip install ^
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
    echo.
    echo ERROR: Some packages failed to install.
    echo Check your internet connection and try again.
    pause
    exit /b 1
)

echo.
echo ============================================
echo  All dependencies installed successfully!
echo  Now run: start_full_system.bat
echo ============================================
pause
