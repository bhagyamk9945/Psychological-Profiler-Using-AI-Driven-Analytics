@echo off
echo Installing core packages...
if exist venv\Scripts\python.exe (
    venv\Scripts\python -m pip install -q uvicorn fastapi sqlalchemy python-multipart python-jose[cryptography] passlib[bcrypt]
) else (
    python -m pip install -q uvicorn fastapi sqlalchemy python-multipart python-jose[cryptography] passlib[bcrypt]
)
echo.
echo Starting backend...
set PYTHONPATH=%~dp0backend;%~dp0
if exist venv\Scripts\python.exe (
    venv\Scripts\python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
) else (
    python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
)
