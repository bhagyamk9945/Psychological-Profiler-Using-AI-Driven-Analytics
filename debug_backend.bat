@echo off
echo STARTING BACKEND DEBUG MODE...
echo.
echo If this window closes immediately, there is a syntax error.
echo.
set PYTHONPATH=%~dp0backend;%~dp0
venv\Scripts\python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
pause
