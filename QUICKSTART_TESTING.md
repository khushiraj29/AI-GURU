# AI GURU - QUICK START & TESTING GUIDE

## Part 1: INSTALLATION & SETUP

### Step 1: Install Dependencies

```bash
cd c:\Users\bibij\AI-GURU\backend
pip install -r ../requirements.txt
```

Or manually:
```bash
pip install flask flask-cors python-dotenv
```

### Step 2: Start Flask Server

**Option A: Basic Start**
```bash
cd c:\Users\bibij\AI-GURU\backend
python app.py
```

**Option B: In PowerShell (Keep terminal open)**
```powershell
cd c:\Users\bibij\AI-GURU\backend
python app.py
```

**Expected Output:**
```
 * Debug mode: off
 * Running on http://127.0.0.1:5000
 * WARNING: This is a development server...
```

---

## Part 2: TESTING PROCEDURES

### Option 1: Run Automated Tests (Easiest)

**In PowerShell:**
```powershell
cd c:\Users\bibij\AI-GURU
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\test_all.ps1
```

This will:
- ✓ Check all modules load
- ✓ Test server health
- ✓ Test user registration
- ✓ Test user login
- ✓ Test session verification
- ✓ Test quiz generation
- ✓ Test quiz submission
- ✓ Test user stats
- ✓ Test leaderboard
- ✓ Test frontend pages

---

### Option 2: Manual Testing with cURL

**Open another PowerShell/CMD terminal:**

#### Test 1: Register User
```bash
curl -X POST http://localhost:5000/api/auth/register ^
  -H "Content-Type: application/json" ^
  -d "{\"username\": \"myuser\", \"password\": \"Test@123\", \"email\": \"my@email.com\", \"class\": \"11\"}"
```

**Expected Response:**
```json
{
  "success": true,
  "message": "Registration successful. Please login.",
  "username": "myuser"
}
```

---

#### Test 2: Login User
```bash
curl -X POST http://localhost:5000/api/auth/login ^
  -H "Content-Type: application/json" ^
  -d "{\"username\": \"myuser\", \"password\": \"Test@123\"}"
```

**Expected Response:**
```json
{
  "success": true,
  "message": "Login successful",
  "session_token": "abc123...",
  "username": "myuser",
  "profile": { ... }
}
```

**Save the `session_token` for next tests!**

---

#### Test 3: Get Quiz Topics
```bash
curl "http://localhost:5000/api/quiz/topics?session_token=YOUR_TOKEN&subject=physics&standard=11"
```

Expected: List of chapters and topics

---

#### Test 4: Generate Quiz
```bash
curl -X POST http://localhost:5000/api/quiz/generate ^
  -H "Content-Type: application/json" ^
  -d "{\"session_token\": \"YOUR_TOKEN\", \"subject\": \"physics\", \"standard\": \"11\", \"chapter_id\": \"1\", \"num_questions\": 5}"
```

Expected: 5 quiz questions

---

### Option 3: Test via Browser

#### Step 1: Register
1. Open browser: `http://localhost:5000/register`
2. Fill form:
   - Username: `browsertest`
   - Email: `browser@test.com`
   - Password: `Browser@123`
   - Confirm: `Browser@123`
   - Class: 11
   - Subject: Physics
   - Accept Terms
3. Click "Create Account"
4. Should see success message → redirect to login

---

#### Step 2: Login
1. Automatically redirected to `http://localhost:5000/login`
2. Enter:
   - Username: `browsertest`
   - Password: `Browser@123`
3. Click "Sign In"
4. Should redirect to dashboard: `http://localhost:5000/gamified`

---

#### Step 3: Take Quiz
1. On dashboard, click "📝 Daily Quiz" tab
2. Select:
   - Subject: Physics
   - Standard: 11
   - Chapter: Kinematics (1st option)
   - Questions: 5
3. Click "🚀 Generate My Quiz"
4. Answer questions by selecting options
5. Click "✅ Submit Quiz"
6. View results page

---

#### Step 4: Check Progress
1. Click "🏅 Leaderboard" tab
2. Should see your user in the rankings
3. Stats should show:
   - Updated points
   - Quiz count increased
   - Progress tracked

---

## Part 3: FULL USER JOURNEY TEST

Complete sequence to verify everything works:

```
1. Open http://localhost:5000/register
   ↓
2. Create account with unique username
   ↓
3. Login page appears automatically
   ↓
4. Enter credentials
   ↓
5. Dashboard loads (http://localhost:5000/gamified)
   ↓
6. Click "Daily Quiz" tab
   ↓
7. Select: Physics → 11 → Kinematics → 5 questions
   ↓
8. "Generate My Quiz" button
   ↓
9. Questions appear (read and select answers)
   ↓
10. "Submit Quiz" button
   ↓
11. Results page shows:
    - Percentage correct
    - Points earned
    - Correct/total count
   ↓
12. "Try Another Quiz" button
   ↓
13. Click "Leaderboard" tab
   ↓
14. Your name appears in rankings
   ↓
15. Click logout (menu → Logout)
   ↓
16. Redirected to login page
   ↓
17. SUCCESS!
```

---

## Part 4: VERIFICATION CHECKLIST

### Backend API Tests
- [ ] GET /api/health (returns healthy status)
- [ ] POST /api/auth/register (user created)
- [ ] POST /api/auth/login (session token returned)
- [ ] GET /api/auth/verify (session validated)
- [ ] GET /api/quiz/topics (chapters returned)
- [ ] POST /api/quiz/generate (questions returned)
- [ ] POST /api/quiz/submit (results returned)
- [ ] GET /api/quiz/stats (user stats returned)
- [ ] GET /api/auth/leaderboard (rankings returned)

### Frontend Tests
- [ ] /register page loads and works
- [ ] /login page loads and works
- [ ] /gamified page loads after login
- [ ] Quiz tab generates quiz
- [ ] Questions display correctly
- [ ] Submit calculates score
- [ ] Results show percentage/points
- [ ] Leaderboard shows users
- [ ] Logout redirects to login

### Data Tests
- [ ] NCERT database has 6 subjects (physics_11, physics_12, etc.)
- [ ] Each subject has multiple chapters (10+)
- [ ] Each chapter has multiple topics (5+)
- [ ] Quiz generation creates valid questions
- [ ] User stats update after quiz
- [ ] Points are added correctly

---

## Part 5: TROUBLESHOOTING

### Issue: "Connection refused" / Server not running
```
Solution:
1. Make sure Flask is running: python app.py
2. Check port 5000 is available
3. Check for error messages in terminal
```

### Issue: "Module not found" error
```
Solution:
1. Make sure you're in backend directory: cd backend
2. Install requirements: pip install -r ../requirements.txt
```

### Issue: CORS errors in browser console
```
Solution:
1. Check app.py has: CORS(app)
2. Restart Flask server
```

### Issue: Session token invalid
```
Solution:
1. Register/login again to get new token
2. Make sure token is passed in requests
3. Session expires after 24 hours
```

### Issue: No quiz questions appear
```
Solution:
1. Check chapter_id is valid (0-10 usually)
2. Check session_token is valid
3. Check subject name is lowercase (physics, not Physics)
4. Check standard is "11" or "12" (string, not number)
```

### Issue: Points not updating
```
Solution:
1. Make sure quiz is submitted successfully
2. Check user stats endpoint: /api/quiz/stats
3. Reload page to refresh stats
```

---

## Part 6: DATABASE & DATA INSPECTION

### Check NCERT Database
```python
cd c:\Users\bibij\AI-GURU\backend
python

>>> from ai_logic.ncert_database import NCERT_DATABASE
>>> list(NCERT_DATABASE.keys())
# Shows: ['physics_11', 'physics_12', 'chemistry_11', ...]

>>> physics_11 = NCERT_DATABASE['physics_11']
>>> len(physics_11)  # Number of chapters
# Shows: 10

>>> physics_11['1']  # First chapter
# Shows: {'name': 'Physical World...', 'topics': [...], ...}
```

### Check Registered Users
```python
>>> from user_auth import user_manager
>>> len(user_manager.users)  # Number of registered users
>>> list(user_manager.users.keys())  # List usernames
```

### Check Active Sessions
```python
>>> len(user_manager.sessions)  # Number of active sessions
```

---

## Part 7: PERFORMANCE TESTING

### Test Response Times
```bash
# Registration time
Measure-Command { curl http://localhost:5000/api/auth/register } | Select TotalMilliseconds

# Login time
Measure-Command { curl http://localhost:5000/api/auth/login } | Select TotalMilliseconds

# Quiz generation time
Measure-Command { curl http://localhost:5000/api/quiz/generate } | Select TotalMilliseconds
```

### Test with Multiple Users
```bash
# Create 10 users
1..10 | % {
  $user = "user$_"
  curl -X POST http://localhost:5000/api/auth/register `
    -H "Content-Type: application/json" `
    -d "{\"username\": \"$user\", \"password\": \"Test@123\", \"email\": \"$user@test.com\", \"class\": \"11\"}"
}
```

---

## Part 8: LOG & DEBUG

### Check Flask Logs
- Keep terminal open where Flask is running
- Watch for errors/warnings in console
- Check request logs (GET/POST paths)

### Browser Developer Tools
1. Open F12 (Developer Tools)
2. Go to "Console" tab - check for JS errors
3. Go to "Network" tab - check API calls
4. Go to "Storage" tab - check localStorage

### Verify LocalStorage
In browser console:
```javascript
console.log(localStorage.getItem('sessionToken'))  // Check token
console.log(localStorage.getItem('username'))      // Check username
localStorage.clear()  // Clear all data (if needed)
```

---

## Part 9: QUICK REFERENCE COMMANDS

### Start Server
```bash
cd backend
python app.py
```

### Run Automated Tests
```powershell
.\test_all.ps1
```

### Test User Registration
```bash
curl -X POST http://localhost:5000/api/auth/register -H "Content-Type: application/json" -d "{\"username\": \"test\", \"password\": \"Test@123\", \"email\": \"t@test.com\", \"class\": \"11\"}"
```

### Test Login
```bash
curl -X POST http://localhost:5000/api/auth/login -H "Content-Type: application/json" -d "{\"username\": \"test\", \"password\": \"Test@123\"}"
```

### Test Quiz Generation
```bash
curl -X POST http://localhost:5000/api/quiz/generate -H "Content-Type: application/json" -d "{\"session_token\": \"TOKEN\", \"subject\": \"physics\", \"standard\": \"11\", \"chapter_id\": \"1\", \"num_questions\": 5}"
```

### Check Server Health
```bash
curl http://localhost:5000/api/health
```

---

## Part 10: NEXT STEPS

After verification:

1. **Deploy**: Move to production server
2. **Domain**: Set up custom domain (example.com)
3. **SSL**: Add HTTPS certificate
4. **Database**: Move from in-memory to persistent (PostgreSQL/SQLite)
5. **Scale**: Add caching, load balancing for multiple servers
6. **Monitor**: Set up logging and monitoring
7. **Backup**: Set up regular backups
8. **Analytics**: Add user analytics tracking

---

**Status:** READY FOR TESTING ✓  
**Version:** 1.0.0  
**Last Updated:** February 2025
