@echo off
set "PROJECT_DIR=e:\MCA NOTES\AI PROJECT - Copy"
cd /d "%PROJECT_DIR%"
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
) else (
    echo Venv not found at %PROJECT_DIR%\venv\Scripts\activate.bat
    exit /b 1
)
set PYTHONPATH=%~dp0backend;%~dp0
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000
