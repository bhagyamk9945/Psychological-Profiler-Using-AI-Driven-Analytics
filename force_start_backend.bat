@echo off
echo ===================================================
echo  CRITICAL FIX: INSTALLING MISSING DEPENDENCIES
echo ===================================================
echo.
echo Installing uvicorn, fastapi, and other missing tools...
echo.
call venv\Scripts\python -m pip install fastapi uvicorn sqlalchemy python-multipart
call venv\Scripts\python -m pip install -r backend\requirements.txt

echo.
echo ===================================================
echo  STARTING BACKEND (Do not close this window)
echo ===================================================
set "PYTHONPATH=%~dp0backend;%~dp0"
call venv\Scripts\python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
pause
