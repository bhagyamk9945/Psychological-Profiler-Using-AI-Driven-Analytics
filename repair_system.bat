@echo off
echo ===================================================
echo  FINAL REPAIR & SYSTEM CHECK
echo ===================================================
echo.

echo 1. Stopping any running python processes...
taskkill /F /IM python.exe > nul 2>&1

echo.
echo 2. Running database repair...
venv\Scripts\python final_fix.py

echo.
echo 3. Verifying users...
venv\Scripts\python check_users.py

echo.
echo ===================================================
echo  IF YOU SEE 'SUCCESS' ABOVE, YOU ARE READY!
echo  Start the app with: start_app.bat
echo ===================================================
pause
