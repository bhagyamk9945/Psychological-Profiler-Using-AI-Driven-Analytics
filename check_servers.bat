@echo off
echo ========================================
echo  Checking Running Servers
echo ========================================
echo.

echo Checking Backend (Port 8000)...
netstat -ano | findstr :8000
echo.

echo Checking Frontend (Port 3000)...
netstat -ano | findstr :3000
echo.

echo ========================================
echo If you see output above, servers are running!
echo ========================================
pause
