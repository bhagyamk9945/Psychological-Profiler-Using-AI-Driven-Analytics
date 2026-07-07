@echo off
echo ========================================
echo  Frontend Client - AI Psychological Profiling
echo  RUNNING ON PORT: 3000
echo ========================================
echo.

cd /d "%~dp0frontend"

if not exist "node_modules" (
    echo node_modules not found. Installing dependencies...
    call npm install --legacy-peer-deps
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: npm install failed. Check Node.js installation.
        pause
        exit /b 1
    )
)

echo Starting React development server...
echo.
echo Frontend will be available at:
echo   http://localhost:3000
echo.
echo Backend must be running at http://localhost:8001
echo.
echo Press Ctrl+C to stop.
echo.

npm start
