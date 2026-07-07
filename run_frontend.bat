@echo off
cd frontend
echo Installing frontend packages...
call npm install --legacy-peer-deps
echo.
echo Starting frontend...
npm start
