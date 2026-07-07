@echo off
echo ========================================
echo  First Time Setup
echo  This will install all dependencies
echo ========================================
echo.

REM Create virtual environment
if not exist "venv" (
    echo [1/4] Creating Python virtual environment...
    python -m venv venv
    echo      Done!
    echo.
) else (
    echo [1/4] Virtual environment already exists
    echo.
)

REM Activate virtual environment
echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat
echo      Done!
echo.

REM Install backend dependencies
echo [3/4] Installing backend dependencies (this may take a few minutes)...
cd backend
python -m pip install -r requirements.txt
cd ..
echo      Done!
echo.

REM Install frontend dependencies
echo [4/4] Installing frontend dependencies (this may take a few minutes)...
cd frontend
call npm install
cd ..
echo      Done!
echo.

echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo You can now run the application using:
echo   start_app.bat
echo.
echo Or run separately:
echo   start_backend.bat (Backend only)
echo   start_frontend.bat (Frontend only)
echo.
pause
