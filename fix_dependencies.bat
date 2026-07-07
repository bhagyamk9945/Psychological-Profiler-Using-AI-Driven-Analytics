@echo off
echo ========================================
echo  Fixing Python Dependencies
echo ========================================
echo.

echo 1. Upgrading PIP...
call venv\Scripts\python -m pip install --upgrade pip setuptools wheel
if errorlevel 1 (
    echo [ERROR] Failed to upgrade pip. check venv.
    pause
    exit /b
)

echo.
echo 2. Installing Stable Dependencies...
echo    (This fixes the build errors with spacy/numpy)
call venv\Scripts\python -m pip install -r backend\requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies.
    pause
    exit /b
)

echo.
echo 3. Downloading spaCy Model...
call venv\Scripts\python -m spacy download en_core_web_sm

echo.
echo ========================================
echo  Dependencies Fixed!
echo ========================================
echo.
echo You can now run: start_app.bat
echo.
pause
