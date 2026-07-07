@echo off
echo ===================================================
echo fixing Database Schema Error...
echo ===================================================
echo.

if exist sql_app.db (
    echo Found existing database. backing up...
    copy sql_app.db sql_app.db.bak
    echo Deleting old database to force schema update...
    del sql_app.db
)

echo.
echo Re-initializing database tables...
call venv\Scripts\python init_db.py

echo.
echo Creating Admin User...
call venv\Scripts\python create_admin.py

echo.
echo ===================================================
echo Database fixed! Schema is now up to date.
echo You can now use the application.
echo ===================================================
pause
