@echo off
REM AI GURU - Quick Deployment Script for Windows

echo.
echo ================================================
echo AI GURU - DEPLOYMENT HELPER
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Download Python from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [OK] Python found
echo.

REM Check if Flask is installed
python -m pip show flask >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing required packages...
    cd backend
    pip install flask flask-cors python-dotenv
    cd ..
    echo [OK] Packages installed
) else (
    echo [OK] Required packages already installed
)

echo.
echo ================================================
echo STARTING AI GURU SERVER
echo ================================================
echo.
echo Server will be available at: http://localhost:5000
echo.
echo Available URLs:
echo   - Register: http://localhost:5000/register
echo   - Login:    http://localhost:5000/login
echo   - Dashboard: http://localhost:5000/gamified
echo.
echo Press Ctrl+C to stop the server
echo.

cd backend
python app.py

pause
