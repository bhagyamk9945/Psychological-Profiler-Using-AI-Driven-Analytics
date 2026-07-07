@echo off
echo ==================================================
echo  AI Psychological Profiling System - Quick Check
echo ==================================================
cd /d "%~dp0"

echo.
echo [1/5] Checking Python...
"venv\Scripts\python.exe" --version
if %ERRORLEVEL% NEQ 0 (
    echo FAIL: Virtual environment not found or Python error.
    echo Solution: Run install_deps.bat first!
    goto :end
) else (
    echo  OK: Python found in venv.
)

echo.
echo [2/5] Checking core dependencies...
"venv\Scripts\python.exe" -c "import fastapi, uvicorn, sqlalchemy, passlib, jose; print('  OK: Core packages installed.')"
if %ERRORLEVEL% NEQ 0 (
    echo FAIL: Missing core packages.
    echo Solution: Run install_deps.bat to install them!
    goto :end
)

echo.
echo [3/5] Checking backend imports...
set "PYTHONPATH=%~dp0"
"venv\Scripts\python.exe" -c "import sys; sys.path.insert(0,'%~dp0'); from backend import main; print('  OK: Backend imports work.')"
if %ERRORLEVEL% NEQ 0 (
    echo FAIL: Backend import error. See error above.
    goto :end
)

echo.
echo [4/5] Checking frontend...
if exist "frontend\node_modules" (
    echo  OK: node_modules found.
) else (
    echo WARN: node_modules missing. Run 'cd frontend ^&^& npm install --legacy-peer-deps'
)

echo.
echo [5/5] Checking ports...
netstat -aon 2>nul | findstr ":8001 " | findstr LISTENING >nul
if %ERRORLEVEL% EQU 0 (
    echo WARN: Port 8001 already in use. Backend may already be running or blocked.
) else (
    echo  OK: Port 8001 is free.
)
netstat -aon 2>nul | findstr ":3000 " | findstr LISTENING >nul
if %ERRORLEVEL% EQU 0 (
    echo WARN: Port 3000 already in use. Frontend may already be running or blocked.
) else (
    echo  OK: Port 3000 is free.
)

echo.
echo ==================================================
echo  All checks passed! Run start_full_system.bat now.
echo ==================================================

:end
echo.
pause
