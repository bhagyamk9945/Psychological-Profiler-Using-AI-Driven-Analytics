@echo off
echo ========================================
echo  Installing Frontend Dependencies
echo ========================================
echo.

cd frontend

echo Cleaning up old installations...
if exist node_modules rmdir /s /q node_modules
if exist package-lock.json del package-lock.json

echo.
echo Installing packages (this may take 2-3 minutes)...
call npm install --legacy-peer-deps

echo.
echo ========================================
echo  Installation Complete!
echo ========================================
echo.
echo You can now start the frontend with:
echo   cd frontend
echo   npm start
echo.
pause
