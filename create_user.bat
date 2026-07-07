@echo off
echo ========================================
echo  Creating Test User
echo ========================================
echo.

REM Activate virtual environment
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
) else (
    echo ERROR: Virtual environment not found!
    pause
    exit
)

echo Creating test user...
python create_test_user.py

echo.
echo ========================================
pause
