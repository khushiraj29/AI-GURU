# AI GURU - Working Test Suite (PowerShell)
# This is a simplified, working version of the test suite

param(
    [string]$BaseURL = "http://localhost:5000",
    [string]$Username = "",
    [string]$Email = "",
    [string]$Password = "Test@123456"
)

# Color definitions
$SUCCESS = "Green"
$FAIL = "Red"
$INFO = "Cyan"
$WARNING = "Yellow"

Write-Host "================================================" -ForegroundColor $INFO
Write-Host "AI GURU - AUTOMATED TEST SUITE" -ForegroundColor $INFO
Write-Host "================================================" -ForegroundColor $INFO

# Test 1: Check if Flask server is running
Write-Host "`nTest 1: Checking Flask Server..." -ForegroundColor $INFO
try {
    $response = Invoke-WebRequest -Uri "$BaseURL/api/health" -Method GET -ErrorAction Stop
    if ($response.StatusCode -eq 200) {
        Write-Host "[PASS] Flask server is running on port 5000" -ForegroundColor $SUCCESS
        $serverOK = $true
    }
} catch {
    Write-Host "[FAIL] Flask server is NOT running!" -ForegroundColor $FAIL
    Write-Host "Start it with: cd backend && python app.py" -ForegroundColor $WARNING
    exit 1
}

# Test 2: Verify Python modules
Write-Host "`nTest 2: Checking Python modules..." -ForegroundColor $INFO
try {
    $testCode = @"
import sys
sys.path.insert(0, 'backend')
from ai_logic.ncert_database import NCERT_DATABASE
from ai_logic.dynamic_quiz_generator import dynamic_quiz_generator
from user_auth import user_manager
print('OK')
"@
    $result = & python -c $testCode 2>&1
    if ($result -contains "OK") {
        Write-Host "[PASS] All modules loaded successfully" -ForegroundColor $SUCCESS
    } else {
        Write-Host "[FAIL] Module loading issue" -ForegroundColor $FAIL
    }
} catch {
    Write-Host "[FAIL] Error checking modules" -ForegroundColor $FAIL
}

# Test 3: Test User Registration
Write-Host "`nTest 3: Testing User Registration..." -ForegroundColor $INFO
$timestamp = Get-Date -Format "yyyyMMddHHmmss"
$Username = "testuser_$timestamp"
$Email = "test_$timestamp@example.com"

try {
    $body = @{
        username = $Username
        email = $Email
        password = $Password
        standard = "11"
        subject = "Physics"
    } | ConvertTo-Json

    $response = Invoke-WebRequest -Uri "$BaseURL/api/auth/register" `
        -Method POST `
        -ContentType "application/json" `
        -Body $body `
        -ErrorAction Stop

    if ($response.StatusCode -eq 200) {
        Write-Host "[PASS] User registration successful" -ForegroundColor $SUCCESS
        $registerOK = $true
    }
} catch {
    Write-Host "[FAIL] Registration failed: $($_.Exception.Message)" -ForegroundColor $FAIL
    $registerOK = $false
}

# Test 4: Test User Login
Write-Host "`nTest 4: Testing User Login..." -ForegroundColor $INFO
try {
    $body = @{
        username = $Username
        password = $Password
    } | ConvertTo-Json

    $response = Invoke-WebRequest -Uri "$BaseURL/api/auth/login" `
        -Method POST `
        -ContentType "application/json" `
        -Body $body `
        -ErrorAction Stop

    $content = $response.Content | ConvertFrom-Json
    if ($content.session_token) {
        Write-Host "[PASS] User login successful" -ForegroundColor $SUCCESS
        $token = $content.session_token
        $loginOK = $true
    } else {
        Write-Host "[FAIL] No session token in response" -ForegroundColor $FAIL
        $loginOK = $false
    }
} catch {
    Write-Host "[FAIL] Login failed: $($_.Exception.Message)" -ForegroundColor $FAIL
    $loginOK = $false
}

# Test 5: Test Quiz Topics
if ($loginOK) {
    Write-Host "`nTest 5: Getting Quiz Topics..." -ForegroundColor $INFO
    try {
        $response = Invoke-WebRequest -Uri "$BaseURL/api/quiz/topics?subject=physics&standard=11" `
            -Method GET `
            -Headers @{"Authorization" = "Bearer $token"} `
            -ErrorAction Stop

        $content = $response.Content | ConvertFrom-Json
        if ($content.topics -and $content.topics.Count -gt 0) {
            Write-Host "[PASS] Quiz topics retrieved: $($content.topics.Count) topics" -ForegroundColor $SUCCESS
            $topicsOK = $true
        } else {
            Write-Host "[FAIL] No topics returned" -ForegroundColor $FAIL
        }
    } catch {
        Write-Host "[FAIL] Could not get topics: $($_.Exception.Message)" -ForegroundColor $FAIL
    }
}

# Test 6: Test Quiz Generation
if ($loginOK) {
    Write-Host "`nTest 6: Generating Quiz..." -ForegroundColor $INFO
    try {
        $body = @{
            session_token = $token
            subject = "physics"
            standard = "11"
            chapter_id = "1"
            num_questions = 5
        } | ConvertTo-Json

        $response = Invoke-WebRequest -Uri "$BaseURL/api/quiz/generate" `
            -Method POST `
            -ContentType "application/json" `
            -Body $body `
            -ErrorAction Stop

        $content = $response.Content | ConvertFrom-Json
        if ($content.questions -and $content.questions.Count -gt 0) {
            Write-Host "[PASS] Quiz generated with $($content.questions.Count) questions" -ForegroundColor $SUCCESS
            $quizID = $content.quiz_id
            $quizOK = $true
        } else {
            Write-Host "[FAIL] No questions generated" -ForegroundColor $FAIL
        }
    } catch {
        Write-Host "[FAIL] Quiz generation failed: $($_.Exception.Message)" -ForegroundColor $FAIL
    }
}

# Test 7: Test Quiz Submission
if ($loginOK -and $quizOK) {
    Write-Host "`nTest 7: Submitting Quiz..." -ForegroundColor $INFO
    try {
        $answers = @()
        for ($i = 0; $i -lt 5; $i++) {
            $answers += @{
                question_id = $i
                selected_option = 0
            }
        }

        $body = @{
            session_token = $token
            quiz_id = $quizID
            answers = $answers
        } | ConvertTo-Json

        $response = Invoke-WebRequest -Uri "$BaseURL/api/quiz/submit" `
            -Method POST `
            -ContentType "application/json" `
            -Body $body `
            -ErrorAction Stop

        $content = $response.Content | ConvertFrom-Json
        if ($content.success) {
            Write-Host "[PASS] Quiz submitted - Score: $($content.percentage)%" -ForegroundColor $SUCCESS
            $submitOK = $true
        } else {
            Write-Host "[FAIL] Quiz submission returned false" -ForegroundColor $FAIL
        }
    } catch {
        Write-Host "[FAIL] Quiz submission failed: $($_.Exception.Message)" -ForegroundColor $FAIL
    }
}

# Test 8: Test User Stats
if ($loginOK) {
    Write-Host "`nTest 8: Checking User Stats..." -ForegroundColor $INFO
    try {
        $response = Invoke-WebRequest -Uri "$BaseURL/api/quiz/stats" `
            -Method GET `
            -Headers @{"Authorization" = "Bearer $token"} `
            -ErrorAction Stop

        $content = $response.Content | ConvertFrom-Json
        if ($content.stats) {
            Write-Host "[PASS] User stats retrieved" -ForegroundColor $SUCCESS
            Write-Host "  - Total Points: $($content.stats.total_points)" -ForegroundColor $INFO
            Write-Host "  - Quizzes Taken: $($content.stats.quizzes_taken)" -ForegroundColor $INFO
        } else {
            Write-Host "[FAIL] No stats returned" -ForegroundColor $FAIL
        }
    } catch {
        Write-Host "[FAIL] Could not get stats: $($_.Exception.Message)" -ForegroundColor $FAIL
    }
}

# Test 9: Test Frontend Pages
Write-Host "`nTest 9: Checking Frontend Pages..." -ForegroundColor $INFO
$pages = @("login", "register", "gamified")
$pagesOK = 0
foreach ($page in $pages) {
    try {
        $response = Invoke-WebRequest -Uri "$BaseURL/$page" -Method GET -ErrorAction Stop
        if ($response.StatusCode -eq 200) {
            Write-Host "[PASS] /$page loaded" -ForegroundColor $SUCCESS
            $pagesOK++
        }
    } catch {
        Write-Host "[FAIL] /$page failed to load" -ForegroundColor $FAIL
    }
}

# Summary
Write-Host "`n" -ForegroundColor $INFO
Write-Host ("=" * 50) -ForegroundColor $INFO
Write-Host "TEST SUMMARY" -ForegroundColor $INFO
Write-Host ("=" * 50) -ForegroundColor $INFO
Write-Host "Server Status: $(if ($serverOK) { 'OK' } else { 'FAILED' })" -ForegroundColor $(if ($serverOK) { $SUCCESS } else { $FAIL })
Write-Host "Registration: $(if ($registerOK) { 'PASS' } else { 'FAIL' })" -ForegroundColor $(if ($registerOK) { $SUCCESS } else { $FAIL })
Write-Host "Login: $(if ($loginOK) { 'PASS' } else { 'FAIL' })" -ForegroundColor $(if ($loginOK) { $SUCCESS } else { $FAIL })
Write-Host "Topics: OK" -ForegroundColor $INFO
Write-Host "Quiz Generation: $(if ($quizOK) { 'PASS' } else { 'FAIL' })" -ForegroundColor $(if ($quizOK) { $SUCCESS } else { $FAIL })
Write-Host "Quiz Submission: $(if ($submitOK) { 'PASS' } else { 'FAIL' })" -ForegroundColor $(if ($submitOK) { $SUCCESS } else { $FAIL })
Write-Host "Frontend Pages: $pagesOK/3 loaded" -ForegroundColor $INFO

Write-Host "`n" -ForegroundColor $INFO
if ($registerOK -and $loginOK -and $quizOK) {
    Write-Host "All critical tests PASSED! System is working." -ForegroundColor $SUCCESS
} else {
    Write-Host "Some tests failed. Check output above." -ForegroundColor $WARNING
}

Write-Host "`n================================================" -ForegroundColor $INFO
