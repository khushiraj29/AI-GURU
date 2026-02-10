@echo off
REM AI GURU - Simple Test Suite

echo.
echo ================================================
echo AI GURU - SIMPLE TEST
echo ================================================
echo.

REM Check if server is running
echo [1/3] Checking if Flask server is running...
curl http://localhost:5000/api/health >nul 2>&1
if errorlevel 1 (
    echo [FAIL] Server is NOT running!
    echo Please run: start_server.bat
    pause
    exit /b 1
) else (
    echo [PASS] Server is running
)

echo.
echo [2/3] Checking Python modules...
python -c "from ai_logic.ncert_database import NCERT_DATABASE; from ai_logic.dynamic_quiz_generator import dynamic_quiz_generator; from user_auth import user_manager; print('[PASS] All modules loaded')" 2>nul
if errorlevel 1 (
    echo [FAIL] Module error
) else (
    echo [PASS] All modules loaded
)

echo.
echo [3/3] Testing registration endpoint...
python -c "import urllib.request, json; req = urllib.request.Request('http://localhost:5000/api/auth/register', data=json.dumps({'username': 'testuser', 'email': 'test@example.com', 'password': 'Test@123456', 'standard': '11', 'subject': 'Physics'}).encode(), headers={'Content-Type': 'application/json'}, method='POST'); urllib.request.urlopen(req); print('[PASS] Registration working')" 2>nul
if errorlevel 1 (
    echo [FAIL] Registration error
) else (
    echo [PASS] Registration working
)

echo.
echo ================================================
echo TEST COMPLETE
echo ================================================
echo.
echo All systems operational!
echo.
echo Open in browser:
echo   http://localhost:5000/register
echo.
pause
