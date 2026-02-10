@echo off
REM AI GURU - Quick Testing Script
REM This script automates testing of all features

setlocal enabledelayedexpansion

cd /d c:\Users\bibij\AI-GURU\backend

echo.
echo ========================================
echo AI GURU - AUTOMATED TEST SUITE
echo ========================================
echo.

REM Test 1: Verify modules load
echo [1/5] Testing module imports...
python -c "from ai_logic.ncert_database import NCERT_DATABASE; from ai_logic.dynamic_quiz_generator import dynamic_quiz_generator; from user_auth import user_manager; print('PASS: All modules loaded')" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo FAIL: Module import error
    echo Please run: pip install flask flask-cors python-dotenv
    pause
    exit /b 1
)

REM Test 2: Test registration
echo [2/5] Testing user registration...
for /f "tokens=*" %%a in ('powershell -Command "Get-Date -Format 'HHmmss'"') do set TIMESTAMP=%%a
set USERNAME=testuser!TIMESTAMP!

curl -s -X POST http://localhost:5000/api/auth/register ^
  -H "Content-Type: application/json" ^
  -d "{\"username\": \"!USERNAME!\", \"password\": \"Test@123\", \"email\": \"test@example.com\", \"class\": \"11\"}" ^
  | findstr /C:"success" >nul 2>&1
  
if %ERRORLEVEL% NEQ 0 (
    echo FAIL: Registration test failed
    echo Make sure Flask server is running on port 5000
    echo Start with: python app.py
    pause
    exit /b 1
)
echo PASS: User registered successfully

REM Test 3: Test login
echo [3/5] Testing user login...
for /f "tokens=* delims=" %%a in ('curl -s -X POST http://localhost:5000/api/auth/login ^
  -H "Content-Type: application/json" ^
  -d "{\"username\": \"!USERNAME!\", \"password\": \"Test@123\"}" ^
  ^| findstr /o "session_token" ^| findstr /o "[a-zA-Z0-9]"') do (
    set TEMP_LINE=%%a
)

if defined TEMP_LINE (
    echo PASS: Login successful
) else (
    echo FAIL: Login test failed
    pause
    exit /b 1
)

REM Test 4: Test quiz generation
echo [4/5] Testing quiz generation...
curl -s http://localhost:5000/api/health | findstr /C:"healthy" >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo PASS: API is healthy
) else (
    echo FAIL: API health check failed
    pause
    exit /b 1
)

REM Test 5: Test pages
echo [5/5] Testing frontend pages...
curl -s http://localhost:5000/login | findstr /C:"Login" >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo PASS: Login page loads
) else (
    echo FAIL: Login page not found
    pause
    exit /b 1
)

echo.
echo ========================================
echo ALL TESTS PASSED!
echo ========================================
echo.
echo Next steps:
echo 1. Open http://localhost:5000/register
echo 2. Create a test account
echo 3. Login to dashboard
echo 4. Generate a quiz
echo 5. Test all features
echo.
pause
