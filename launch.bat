@echo off
echo ===================================================
echo  FINAL LAUNCH PREP
echo ===================================================
echo.
echo Installing missing email-validator...
call venv\Scripts\python -m pip install email-validator
echo.
echo ===================================================
echo  STARTING APPLICATION
echo ===================================================
call start_app.bat
