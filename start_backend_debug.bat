@echo off
echo Starting Backend... > backend.log
set PYTHONPATH=%~dp0backend;%~dp0
venv\Scripts\python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 >> backend.log 2>&1
