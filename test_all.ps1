# AI GURU - Comprehensive PowerShell Testing Script
# Run this in PowerShell to test all features

$ErrorActionPreference = "Continue"
$BASE_URL = "http://localhost:5000"

# Color codes
$SUCCESS = "Green"
$FAIL = "Red"
$INFO = "Cyan"
$WARNING = "Yellow"

function Write-TestHeader {
    param([string]$Title)
    Write-Host "`n" -ForegroundColor $INFO
    Write-Host "=" * 70 -ForegroundColor $INFO
    Write-Host "TEST: $Title" -ForegroundColor $INFO
    Write-Host "=" * 70 -ForegroundColor $INFO
}

function Write-TestResult {
    param([string]$Message, [bool]$Pass)
    $Color = if ($Pass) { $SUCCESS } else { $FAIL }
    $Status = if ($Pass) { "[PASS]" } else { "[FAIL]" }
    Write-Host "$Status $Message" -ForegroundColor $Color
}

function Test-ModuleImports {
    Write-TestHeader "Module Imports"
    
    try {
        Set-Location "c:\Users\bibij\AI-GURU\backend"
        
        $result = python -c @"
import sys
sys.path.insert(0, '.')
from ai_logic.ncert_database import NCERT_DATABASE
from ai_logic.dynamic_quiz_generator import dynamic_quiz_generator
from user_auth import user_manager
print('OK')
"@ 2>&1
        
        if ($result -eq "OK") {
            Write-TestResult "All modules imported successfully" $true
            return $true
        }
    }
    catch {
        Write-TestResult "Module import failed: $_" $false
    }
    return $false
}

function Test-ServerHealth {
    Write-TestHeader "Server Health Check"
    
    try {
        $response = Invoke-WebRequest -Uri "$BASE_URL/api/health" -ErrorAction Stop
        
        if ($response.StatusCode -eq 200) {
            Write-TestResult "Server is running and healthy" $true
            Write-Host "Response: $($response.Content)" -ForegroundColor $INFO
            return $true
        }
    }
    catch {
        Write-TestResult "Server health check failed: $_" $false
        Write-Host "Make sure Flask server is running: python app.py" -ForegroundColor $WARNING
    }
    return $false
}

function Test-Registration {
    Write-TestHeader "User Registration"
    
    $timestamp = Get-Date -Format "HHmmss"
    $username = "testuser_$timestamp"
    $email = "test_$timestamp@example.com"
    
    $body = @{
        username = $username
        password = "Test@123"
        email = $email
        class = "11"
    } | ConvertTo-Json
    
    try {
        $response = Invoke-WebRequest -Uri "$BASE_URL/api/auth/register" `
            -Method POST `
            -Headers @{"Content-Type" = "application/json"} `
            -Body $body `
            -ErrorAction Stop
        
        $result = $response.Content | ConvertFrom-Json
        
        if ($result.success) {
            Write-TestResult "Registration successful for user: $username" $true
            Write-Host "Message: $($result.message)" -ForegroundColor $INFO
            return @{ success = $true; username = $username }
        }
    }
    catch {
        Write-TestResult "Registration failed: $_" $false
    }
    return @{ success = $false }
}

function Test-Login {
    param([string]$Username, [string]$Password = "Test@123")
    
    Write-TestHeader "User Login"
    
    $body = @{
        username = $Username
        password = $Password
    } | ConvertTo-Json
    
    try {
        $response = Invoke-WebRequest -Uri "$BASE_URL/api/auth/login" `
            -Method POST `
            -Headers @{"Content-Type" = "application/json"} `
            -Body $body `
            -ErrorAction Stop
        
        $result = $response.Content | ConvertFrom-Json
        
        if ($result.success) {
            Write-TestResult "Login successful for user: $Username" $true
            Write-Host "Session Token: $($result.session_token.Substring(0, 20))..." -ForegroundColor $INFO
            return @{ success = $true; token = $result.session_token }
        }
    }
    catch {
        Write-TestResult "Login failed: $_" $false
    }
    return @{ success = $false }
}

function Test-SessionVerification {
    param([string]$SessionToken)
    
    Write-TestHeader "Session Verification"
    
    try {
        $response = Invoke-WebRequest -Uri "$BASE_URL/api/auth/verify?session_token=$SessionToken" `
            -ErrorAction Stop
        
        $result = $response.Content | ConvertFrom-Json
        
        if ($result.success) {
            Write-TestResult "Session verified for user: $($result.username)" $true
            return $true
        }
    }
    catch {
        Write-TestResult "Session verification failed: $_" $false
    }
    return $false
}

function Test-QuizTopics {
    param([string]$SessionToken)
    
    Write-TestHeader "Quiz Topics Retrieval"
    
    try {
        $url = "$BASE_URL/api/quiz/topics?session_token=$SessionToken&subject=physics&standard=11"
        $response = Invoke-WebRequest -Uri $url -ErrorAction Stop
        
        $result = $response.Content | ConvertFrom-Json
        
        if ($result.success) {
            Write-TestResult "Retrieved quiz topics" $true
            Write-Host "Subject: $($result.subject), Standard: $($result.standard)" -ForegroundColor $INFO
            Write-Host "Total Chapters: $($result.total_chapters)" -ForegroundColor $INFO
            
            if ($result.chapters.Count -gt 0) {
                Write-Host "First Chapter: $($result.chapters[0].chapter_name)" -ForegroundColor $INFO
            }
            return @{ success = $true; chapters = $result.chapters }
        }
    }
    catch {
        Write-TestResult "Quiz topics retrieval failed: $_" $false
    }
    return @{ success = $false }
}

function Test-QuizGeneration {
    param([string]$SessionToken, [string]$ChapterId = "1")
    
    Write-TestHeader "Quiz Generation"
    
    $body = @{
        session_token = $SessionToken
        subject = "physics"
        standard = "11"
        chapter_id = $ChapterId
        num_questions = 5
    } | ConvertTo-Json
    
    try {
        $response = Invoke-WebRequest -Uri "$BASE_URL/api/quiz/generate" `
            -Method POST `
            -Headers @{"Content-Type" = "application/json"} `
            -Body $body `
            -ErrorAction Stop
        
        $result = $response.Content | ConvertFrom-Json
        
        if ($result.success) {
            Write-TestResult "Quiz generated successfully" $true
            Write-Host "Quiz ID: $($result.quiz_id)" -ForegroundColor $INFO
            Write-Host "Total Questions: $($result.total_questions)" -ForegroundColor $INFO
            
            if ($result.questions.Count -gt 0) {
                Write-Host "First Question: $($result.questions[0].question.Substring(0, 50))..." -ForegroundColor $INFO
            }
            return @{ success = $true; quizId = $result.quiz_id; questions = $result.questions }
        }
    }
    catch {
        Write-TestResult "Quiz generation failed: $_" $false
    }
    return @{ success = $false }
}

function Test-QuizSubmission {
    param([string]$SessionToken, [string]$QuizId, [array]$Questions)
    
    Write-TestHeader "Quiz Submission"
    
    # Create dummy answers
    $answers = @()
    for ($i = 0; $i -lt $Questions.Count; $i++) {
        $answers += @{
            question_id = $i
            selected_option = Get-Random -Minimum 0 -Maximum 4
        }
    }
    
    $body = @{
        session_token = $SessionToken
        quiz_id = $QuizId
        answers = $answers
    } | ConvertTo-Json
    
    try {
        $response = Invoke-WebRequest -Uri "$BASE_URL/api/quiz/submit" `
            -Method POST `
            -Headers @{"Content-Type" = "application/json"} `
            -Body $body `
            -ErrorAction Stop
        
        $result = $response.Content | ConvertFrom-Json
        
        if ($result.success) {
            Write-TestResult "Quiz submitted successfully" $true
            Write-Host "Score: $($result.correct_answers)/$($result.total_questions) ($($result.percentage)%)" -ForegroundColor $INFO
            Write-Host "Points Earned: $($result.total_points)" -ForegroundColor $INFO
            return @{ success = $true; score = $result }
        }
    }
    catch {
        Write-TestResult "Quiz submission failed: $_" $false
    }
    return @{ success = $false }
}

function Test-UserStats {
    param([string]$SessionToken)
    
    Write-TestHeader "User Statistics"
    
    try {
        $url = "$BASE_URL/api/quiz/stats?session_token=$SessionToken"
        $response = Invoke-WebRequest -Uri $url -ErrorAction Stop
        
        $result = $response.Content | ConvertFrom-Json
        
        if ($result.success) {
            Write-TestResult "User stats retrieved" $true
            $stats = $result.stats
            Write-Host "Username: $($stats.username)" -ForegroundColor $INFO
            Write-Host "Total Points: $($stats.total_points)" -ForegroundColor $INFO
            Write-Host "Quizzes Taken: $($stats.quizzes_taken)" -ForegroundColor $INFO
            Write-Host "Average Score: $($stats.average_quiz_score)%" -ForegroundColor $INFO
            return $true
        }
    }
    catch {
        Write-TestResult "User stats retrieval failed: $_" $false
    }
    return $false
}

function Test-Leaderboard {
    param([string]$SessionToken)
    
    Write-TestHeader "Leaderboard"
    
    try {
        $url = "$BASE_URL/api/auth/leaderboard?session_token=$SessionToken"
        $response = Invoke-WebRequest -Uri $url -ErrorAction Stop
        
        $result = $response.Content | ConvertFrom-Json
        
        if ($result.success) {
            Write-TestResult "Leaderboard retrieved" $true
            Write-Host "Top Users:" -ForegroundColor $INFO
            
            $result.leaderboard | Select-Object -First 5 | ForEach-Object {
                $user = $_
                Write-Host "  - $($user.username): $($user.stats.total_points) points" -ForegroundColor $INFO
            }
            return $true
        }
    }
    catch {
        Write-TestResult "Leaderboard retrieval failed: $_" $false
    }
    return $false
}

function Test-FrontendPages {
    Write-TestHeader "Frontend Pages"
    
    $pages = @("login", "register", "gamified")
    $pass = 0
    
    foreach ($page in $pages) {
        try {
            $response = Invoke-WebRequest -Uri "$BASE_URL/$page" -ErrorAction Stop
            if ($response.StatusCode -eq 200) {
                Write-TestResult "Page /$page loads successfully" $true
                $pass++
            }
        }
        catch {
            Write-TestResult "Page /$page failed to load" $false
        }
    }
    
    return $pass -eq $pages.Count
}

# Main Test Suite
function Main {
    Write-Host "`n`n" -ForegroundColor $INFO
    Write-Host "╔════════════════════════════════════════════════════════════════════╗" -ForegroundColor $INFO
    Write-Host "║           AI GURU - COMPREHENSIVE TEST SUITE                       ║" -ForegroundColor $INFO
    Write-Host "╚════════════════════════════════════════════════════════════════════╝" -ForegroundColor $INFO
    
    $results = @{}
    
    # Test 1: Module Imports
    $results.modules = Test-ModuleImports
    
    # Test 2: Server Health
    $results.health = Test-ServerHealth
    if (-not $results.health) {
        Write-Host "`n[!] CRITICAL: Flask server is not running!" -ForegroundColor $FAIL
        Write-Host "    Start the server with: python app.py" -ForegroundColor $WARNING
        return
    }
    
    # Test 3: Frontend Pages
    $results.pages = Test-FrontendPages
    
    # Test 4: Registration
    $regResult = Test-Registration
    $results.registration = $regResult.success
    
    if ($regResult.success) {
        # Test 5: Login
        $loginResult = Test-Login -Username $regResult.username
        $results.login = $loginResult.success
        
        if ($loginResult.success) {
            $token = $loginResult.token
            
            # Test 6: Session Verification
            $results.session = Test-SessionVerification -SessionToken $token
            
            # Test 7: Quiz Topics
            $topicsResult = Test-QuizTopics -SessionToken $token
            $results.topics = $topicsResult.success
            
            # Test 8: Quiz Generation
            $quizResult = Test-QuizGeneration -SessionToken $token -ChapterId "1"
            $results.quiz_gen = $quizResult.success
            
            if ($quizResult.success) {
                # Test 9: Quiz Submission
                $submitResult = Test-QuizSubmission -SessionToken $token -QuizId $quizResult.quizId -Questions $quizResult.questions
                $results.quiz_submit = $submitResult.success
                
                # Test 10: User Stats
                $results.stats = Test-UserStats -SessionToken $token
                
                # Test 11: Leaderboard
                $results.leaderboard = Test-Leaderboard -SessionToken $token
            }
        }
    }
    
    # Summary
    Write-Host "`n" -ForegroundColor $INFO
    Write-Host ("=" * 70) -ForegroundColor $INFO
    Write-Host "TEST SUMMARY" -ForegroundColor $INFO
    Write-Host ("=" * 70) -ForegroundColor $INFO
    
    $passed = ($results.Values | Where-Object { $_ -eq $true }).Count
    $total = $results.Count
    
    Write-Host "Passed: $passed/$total" -ForegroundColor $(if ($passed -eq $total) { $SUCCESS } else { $WARNING })
    
    Write-Host "`n" -ForegroundColor $INFO
    Write-Host "Individual Results:" -ForegroundColor $INFO
    $results.GetEnumerator() | ForEach-Object {
        $color = if ($_.Value) { $SUCCESS } else { $FAIL }
        $status = if ($_.Value) { "PASS" } else { "FAIL" }
        Write-Host "  [$status] $($_.Key)" -ForegroundColor $color
    }
    
    Write-Host "`n" -ForegroundColor $INFO
    if ($passed -eq $total) {
        Write-Host "ALL TESTS PASSED! You're ready to use AI GURU!" -ForegroundColor $SUCCESS
    } else {
        Write-Host "Some tests failed. Check the output above for details." -ForegroundColor $WARNING
    }
    
    Write-Host "`n" -ForegroundColor $INFO
}

# Run tests
Main
