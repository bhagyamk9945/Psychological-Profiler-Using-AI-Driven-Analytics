@echo off
echo ========================================
echo  Python 3.7 Compatibility Fix
echo ========================================
echo.

if not exist venv\Scripts\python.exe (
    echo Venv not found.
    pause
    exit
)

echo Force installing compatible versions for Python 3.7...
venv\Scripts\python.exe -m pip install "fastapi<0.99.0" "pydantic<2.0.0" "uvicorn<0.20.0" "bcrypt<4.0.0" "passlib[bcrypt]" "python-jose[cryptography]"

echo.
echo Fix complete. Please restart the backend.
pause
