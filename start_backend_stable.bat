@echo off
echo ========================================
echo  ULTRA STABLE BACKEND START
echo ========================================
echo.

set LOGFILE=backend_startup_debug.log
echo Startup attempt at %DATE% %TIME% > %LOGFILE%

cd /d "e:\MCA NOTES\AI PROJECT - Copy"

if exist "venv\Scripts\python.exe" (
    echo [OK] Virtual Environment Python found. >> %LOGFILE%
    echo Using Virtual Environment...
) else (
    echo [ERROR] Virtual environment not found at venv\Scripts\python.exe >> %LOGFILE%
    echo ERROR: Virtual environment not found!
    echo Please make sure the folder 'venv' exists in e:\MCA NOTES\AI PROJECT - Copy
    pause
    exit /b 1
)

echo Starting FastAPI backend...
echo Backend logs will be saved to %LOGFILE%
echo.

REM Try to run using full path for both python and uvicorn module
set PYTHONPATH=%~dp0backend;%~dp0
"venv\Scripts\python.exe" -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 >> %LOGFILE% 2>&1

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [CRITICAL ERROR] Backend failed to start.
    echo Check %LOGFILE% for details.
    type %LOGFILE%
)

echo.
echo Backend server process ended.
pause
