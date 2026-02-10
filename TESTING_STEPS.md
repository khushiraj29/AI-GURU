# AI GURU - COMPREHENSIVE TESTING GUIDE

## STEP 1: Install Requirements

```bash
cd backend
pip install flask flask-cors python-dotenv
```

Verify installation:
```bash
pip list | findstr flask
```

---

## STEP 2: Start Flask Server

### Option A: Basic Start
```bash
cd c:\Users\bibij\AI-GURU\backend
python app.py
```

### Option B: Debug Mode
```bash
set FLASK_ENV=development
set FLASK_DEBUG=1
python app.py
```

**Expected Output:**
```
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * WARNING: This is a development server. Do not use it in production applications.
```

### Option C: With Custom Port
```bash
python -c "from app import app; app.run(host='0.0.0.0', port=8080, debug=True)"
```

---

## STEP 3: Test Endpoints with cURL

### 3.1 Test User Registration

**Command:**
```bash
curl -X POST http://localhost:5000/api/auth/register ^
  -H "Content-Type: application/json" ^
  -d "{\"username\": \"testuser123\", \"password\": \"Test@123\", \"email\": \"test@example.com\", \"class\": \"11\"}"
```

**Expected Response (201):**
```json
{
  "success": true,
  "message": "Registration successful. Please login.",
  "username": "testuser123"
}
```

**Test Cases:**
- Register with valid data ✓
- Register with existing username (should fail)
- Register with invalid email
- Register with weak password
- Register with missing fields

---

### 3.2 Test User Login

**Command:**
```bash
curl -X POST http://localhost:5000/api/auth/login ^
  -H "Content-Type: application/json" ^
  -d "{\"username\": \"testuser123\", \"password\": \"Test@123\"}"
```

**Expected Response (200):**
```json
{
  "success": true,
  "message": "Login successful",
  "session_token": "abc123xyz...",
  "username": "testuser123",
  "profile": { ... }
}
```

**Save the session_token for next tests!**

---

### 3.3 Test Session Verification

**Command:**
```bash
curl "http://localhost:5000/api/auth/verify?session_token=YOUR_SESSION_TOKEN"
```

**Expected Response (200):**
```json
{
  "success": true,
  "username": "testuser123",
  "profile": { ... }
}
```

---

### 3.4 Test Quiz Topics

**Command:**
```bash
curl "http://localhost:5000/api/quiz/topics?session_token=YOUR_SESSION_TOKEN&subject=physics&standard=11"
```

**Expected Response (200):**
```json
{
  "success": true,
  "subject": "physics",
  "standard": "11",
  "chapters": [ ... ],
  "total_chapters": 10
}
```

---

### 3.5 Test Quiz Generation

**Command:**
```bash
curl -X POST http://localhost:5000/api/quiz/generate ^
  -H "Content-Type: application/json" ^
  -d "{\"session_token\": \"YOUR_SESSION_TOKEN\", \"subject\": \"physics\", \"standard\": \"11\", \"chapter_id\": 0, \"num_questions\": 5}"
```

**Expected Response (200):**
```json
{
  "success": true,
  "quiz_id": "quiz_physics_11_0_...",
  "total_questions": 5,
  "questions": [ ... ]
}
```

---

### 3.6 Test Quiz Submission

**Command:**
```bash
curl -X POST http://localhost:5000/api/quiz/submit ^
  -H "Content-Type: application/json" ^
  -d "{\"session_token\": \"YOUR_SESSION_TOKEN\", \"quiz_id\": \"quiz_physics_11_0_...\", \"answers\": [{\"question_id\": 0, \"selected_option\": 0}]}"
```

**Expected Response (200):**
```json
{
  "success": true,
  "correct_answers": 1,
  "total_questions": 5,
  "total_points": 5,
  "percentage": 20.0,
  "message": "Quiz completed! You got 1/5 correct."
}
```

---

## STEP 4: Test Frontend Pages

### 4.1 Test Registration Page

1. Open browser: `http://localhost:5000/register`
2. Fill form:
   - Username: `frontendtest`
   - Email: `frontend@test.com`
   - Password: `Frontend@123`
   - Confirm: `Frontend@123`
   - Class: 12
   - Subject: Chemistry
   - Accept terms
3. Click "Create Account"
4. Expected: Success message → Redirect to login

---

### 4.2 Test Login Page

1. Open browser: `http://localhost:5000/login`
2. Enter:
   - Username: `frontendtest`
   - Password: `Frontend@123`
3. Click "Sign In"
4. Expected: Success message → Redirect to `/gamified` dashboard
5. Verify localStorage has session token:
   ```javascript
   console.log(localStorage.getItem('sessionToken'))
   ```

---

### 4.3 Test Dashboard Features

1. After login, you should see:
   - User name in top-right
   - Stats sidebar (Streak, Points, Questions, Rank)
   - Three tabs: "Ask Guru", "Daily Quiz", "Leaderboard"

2. Test "Daily Quiz" tab:
   - Click "Daily Quiz" tab
   - Select Subject: Physics
   - Select Standard: 11
   - Select Chapter: Kinematics (first option)
   - Select Questions: 10
   - Click "Generate My Quiz"
   - Expected: 10 questions appear

3. Answer questions and submit:
   - Select one option for each question
   - Click "Submit Quiz"
   - Expected: Results page with score

4. Check stats updated:
   - Total Points should increase
   - Questions Asked should increase

---

### 4.4 Test Leaderboard

1. Click "Leaderboard" tab
2. Should show top users with rankings
3. Your user should appear in the list

---

## STEP 5: Automated Testing Script

Create file: `test_api.py`

```python
import requests
import json

BASE_URL = "http://localhost:5000"

def test_registration():
    """Test user registration"""
    print("\n[TEST] User Registration")
    data = {
        "username": "autotest_" + str(int(time.time())),
        "password": "Test@123",
        "email": f"test{int(time.time())}@example.com",
        "class": "11"
    }
    response = requests.post(f"{BASE_URL}/api/auth/register", json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    return response.json()

def test_login(username, password):
    """Test user login"""
    print("\n[TEST] User Login")
    data = {"username": username, "password": password}
    response = requests.post(f"{BASE_URL}/api/auth/login", json=data)
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Response: {result}")
    return result.get("session_token")

def test_quiz_topics(session_token):
    """Test getting quiz topics"""
    print("\n[TEST] Get Quiz Topics")
    params = {
        "session_token": session_token,
        "subject": "physics",
        "standard": "11"
    }
    response = requests.get(f"{BASE_URL}/api/quiz/topics", params=params)
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Chapters: {len(result.get('chapters', []))}")
    return response.json()

def test_generate_quiz(session_token):
    """Test quiz generation"""
    print("\n[TEST] Generate Quiz")
    data = {
        "session_token": session_token,
        "subject": "physics",
        "standard": "11",
        "chapter_id": 0,
        "num_questions": 3
    }
    response = requests.post(f"{BASE_URL}/api/quiz/generate", json=data)
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Questions: {result.get('total_questions')}")
    return result

if __name__ == "__main__":
    import time
    
    print("="*60)
    print("AI GURU API TEST SUITE")
    print("="*60)
    
    # Test 1: Register
    reg_result = test_registration()
    username = reg_result.get("username")
    
    # Test 2: Login
    token = test_login(username, "Test@123")
    
    # Test 3: Get Topics
    if token:
        topics = test_quiz_topics(token)
        
    # Test 4: Generate Quiz
    if token:
        quiz = test_generate_quiz(token)
    
    print("\n" + "="*60)
    print("TEST SUITE COMPLETE")
    print("="*60)
```

**Run tests:**
```bash
cd backend
python test_api.py
```

---

## STEP 6: Test Error Cases

### 6.1 Invalid Session
```bash
curl "http://localhost:5000/api/quiz/topics?session_token=invalid_token&subject=physics&standard=11"
```
Expected: 401 Unauthorized

### 6.2 Missing Parameters
```bash
curl -X POST http://localhost:5000/api/auth/register ^
  -H "Content-Type: application/json" ^
  -d "{\"username\": \"test\"}"
```
Expected: 400 Bad Request

### 6.3 Invalid Subject
```bash
curl "http://localhost:5000/api/quiz/topics?session_token=TOKEN&subject=invalid&standard=11"
```
Expected: 404 Not Found or error

---

## STEP 7: Performance Testing

### Test 1: Response Time
```bash
# Time login request
Measure-Command { curl http://localhost:5000/api/auth/login }
```

### Test 2: Concurrent Users
```bash
# Simulate 10 concurrent quiz generations
1..10 | % { Start-Process -NoNewWindow { curl http://localhost:5000/api/quiz/topics } }
```

### Test 3: Load Testing with Apache Bench
```bash
ab -n 100 -c 10 http://localhost:5000/api/health
```

---

## STEP 8: Browser Developer Tools Testing

1. **Open F12** (Developer Tools)
2. Go to **Network** tab
3. Perform these actions and observe:
   - Register (watch POST /api/auth/register)
   - Login (watch POST /api/auth/login)
   - Generate quiz (watch POST /api/quiz/generate)
   - Submit quiz (watch POST /api/quiz/submit)

4. Check **Console** tab:
   - Look for JavaScript errors
   - Verify sessionToken is stored
   - Test: `localStorage.getItem('sessionToken')`

5. Check **Storage** tab:
   - Verify localStorage has sessionToken
   - Verify cookies (if any)

---

## STEP 9: Database Testing

### Test User Storage
```python
from user_auth import user_manager

# Check registered users
print(len(user_manager.users))

# Get specific user
user = user_manager.get_user_profile("testuser123")
print(user)

# Check sessions
print(len(user_manager.sessions))
```

### Test NCERT Database
```python
from ai_logic.ncert_database import NCERT_DATABASE

# List all subjects
print(NCERT_DATABASE.keys())

# Get physics chapters
physics_11 = NCERT_DATABASE.get('physics', {}).get('11', {})
print(f"Physics 11: {len(physics_11.get('chapters', []))} chapters")

# Get topics from chapter 0
if physics_11.get('chapters'):
    ch0 = physics_11['chapters'][0]
    print(f"Chapter 0: {ch0.get('name')}")
    print(f"Topics: {ch0.get('topics')}")
```

### Test Quiz Generation
```python
from ai_logic.dynamic_quiz_generator import dynamic_quiz_generator

# Get available topics
topics = dynamic_quiz_generator.get_available_topics('physics', '11')
print(f"Physics 11 has {len(topics)} chapters")

# Generate quiz
quiz = dynamic_quiz_generator.generate_quiz_from_topic(
    'physics', '11', 0, 5
)
print(f"Generated {len(quiz)} questions")
print(f"First question: {quiz[0].get('question')}")
```

---

## STEP 10: Full User Journey Test

```
1. Open http://localhost:5000/register
2. Create account:
   - Username: journeytest
   - Email: journey@test.com
   - Password: Journey@123
   - Class: 11
   - Subject: Physics
3. Register → Login page
4. Login with credentials
5. Redirected to dashboard
6. Click "Daily Quiz"
7. Generate quiz (Physics, 11, Kinematics, 5 questions)
8. Answer all questions
9. Submit quiz
10. View results
11. Check leaderboard (your name should appear)
12. Logout
13. Verify logged out and redirected to login
```

---

## Testing Checklist

### Backend API Tests
- [ ] POST /api/auth/register - Success
- [ ] POST /api/auth/register - Duplicate user
- [ ] POST /api/auth/register - Weak password
- [ ] POST /api/auth/login - Success
- [ ] POST /api/auth/login - Wrong password
- [ ] GET /api/auth/verify - Valid token
- [ ] GET /api/auth/verify - Invalid token
- [ ] GET /api/quiz/topics - Valid params
- [ ] GET /api/quiz/topics - Invalid subject
- [ ] POST /api/quiz/generate - Success
- [ ] POST /api/quiz/submit - Success
- [ ] GET /api/quiz/stats - Valid session
- [ ] GET /api/auth/leaderboard - Updates after quiz

### Frontend Tests
- [ ] Registration page loads
- [ ] Login page loads
- [ ] Dashboard loads after login
- [ ] Quiz tab generates quiz
- [ ] Quiz questions display
- [ ] Quiz submission works
- [ ] Results display correctly
- [ ] Leaderboard shows users
- [ ] Logout works
- [ ] Session auto-verification on reload

### Security Tests
- [ ] Invalid session rejected
- [ ] Weak passwords rejected
- [ ] SQL injection attempts blocked
- [ ] XSS attempts blocked
- [ ] CSRF protection (if applicable)

---

## Troubleshooting

### Issue: Module not found
```
Solution: Make sure you're in backend directory
cd backend
```

### Issue: Port 5000 already in use
```
Solution: Use different port
python -c "from app import app; app.run(port=8080)"
```

### Issue: CORS errors in browser
```
Solution: Check CORS configuration in app.py
Should have: CORS(app)
```

### Issue: Session token invalid
```
Solution: Make sure token is passed correctly in requests
Check: ?session_token=YOUR_TOKEN
```

### Issue: Database not loading
```
Solution: Verify files exist
nc backend/ai_logic/ncert_database.py
```

---

**Testing Date:** [Current Date]
**Status:** Ready for Testing
**Last Updated:** 2025
