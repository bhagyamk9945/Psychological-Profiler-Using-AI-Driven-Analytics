@echo off
echo Installing missing libraries...
call venv\Scripts\activate.bat
python -m pip install python-jose[cryptography] passlib[bcrypt]
if %ERRORLEVEL% NEQ 0 (
    echo Failed to install extras, trying basic...
    python -m pip install python-jose passlib bcrypt
)
echo Verifying installation...
python -c "import jose; print('jose imported')"
python -c "import passlib; print('passlib imported')"
pause
