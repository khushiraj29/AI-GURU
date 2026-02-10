# AI GURU - Testing & Quick Start Guide

## Quick Start

### 1. Install Requirements
```bash
cd backend
pip install -r ../requirements.txt
```

### 2. Run Flask App
```bash
python app.py
```

The server will start at `http://localhost:5000`

### 3. Access the Platform

#### New User:
1. Go to `http://localhost:5000/register`
2. Create account with:
   - Username: `student123`
   - Email: `student@test.com`
   - Password: `Test@123` (must have uppercase, lowercase, number)
   - Class: `11`
   - Subject: `Physics`
3. Click "Create Account"
4. Redirected to login page
5. Enter credentials and login
6. Redirected to dashboard

#### Existing User:
1. Go to `http://localhost:5000/login`
2. Enter username and password
3. Access dashboard

---

## Testing Features

### Feature 1: NCERT Database

**What It Does:**
- Stores complete NCERT curriculum for Physics, Chemistry, Mathematics (11th & 12th)
- Organizes content by subject → standard → chapter → topics

**How to Verify:**
```python
# In Python shell:
from backend.ai_logic.ncert_database import NCERT_DATABASE

# Check available subjects
print(NCERT_DATABASE.keys())
# Output: dict_keys(['physics', 'chemistry', 'mathematics'])

# Check Physics 11th chapters
physics_11 = NCERT_DATABASE['physics']['11']
print(f"Number of chapters: {len(physics_11['chapters'])}")

# Get first chapter
chapter_0 = physics_11['chapters'][0]
print(f"Chapter name: {chapter_0['name']}")
print(f"Topics: {chapter_0['topics']}")
print(f"Key concepts: {chapter_0['key_concepts']}")
```

**Expected Output:**
```
Chapter name: Kinematics
Topics: ['Motion in 1D', 'Motion in 2D', 'Graphs', 'Equations', ...]
Key concepts: ['Displacement', 'Velocity', 'Acceleration', ...]
```

---

### Feature 2: User Authentication

**Test Case 1: Registration**

```
1. Navigate to: http://localhost:5000/register
2. Fill form:
   - Username: testuser
   - Email: test@example.com
   - Password: Secure@123
   - Confirm Password: Secure@123
   - Class: 12
   - Subject: Chemistry
   - Accept Terms
3. Expected: Success message + redirect to login
```

**Test Case 2: Invalid Registration**

```
1. Try to register with:
   - Username: ab (too short)
   - Expected: Error message "Username must be at least 3 characters"
   
2. Try with password: Pass123 (then confirm Pass124)
   - Expected: Error message "Passwords do not match"
   
3. Try with password: password (no uppercase/number)
   - Expected: Error message about password requirements
```

**Test Case 3: Login**

```
1. Navigate to: http://localhost:5000/login
2. Enter:
   - Username: testuser
   - Password: Secure@123
3. Expected: Success message + redirect to dashboard
```

**Test Case 4: Session Verification**

```
1. After login, open browser console (F12)
2. Check localStorage:
   console.log(localStorage.getItem('sessionToken'))
3. Should see a token string
4. Close and reopen page - should auto-verify and stay logged in
5. Delete token from localStorage
6. Refresh page - should redirect to login
```

---

### Feature 3: Dynamic Quiz Generation

**Test Case 1: Topic Selection**

```
1. Login to dashboard
2. Click "Daily Quiz" tab
3. Select:
   - Subject: Physics
   - Standard: 11
   - Chapter: Kinematics
   - Questions: 5
4. Click "Generate My Quiz"
5. Expected: 5 physics questions about kinematics appear
```

**Test Case 2: Quiz Generation Validation**

```
1. Try to generate quiz without selecting chapter
2. Expected: Error message "Please select subject, standard, and chapter"

3. Try different combinations:
   - Chemistry, 12, Atomic Structure, 10 questions
   - Mathematics, 11, Sets, 15 questions
4. Expected: Questions successfully generated for each
```

**Test Case 3: Quiz Submission**

```
1. Generate a quiz
2. Answer all questions (select one option each)
3. Click "Submit Quiz"
4. Expected: 
   - Results page appears
   - Shows percentage correct
   - Shows points earned
   - Shows "Try Another Quiz" button
```

**Test Case 4: Quiz Statistics**

```
1. After submitting quiz, check dashboard stats
2. Expected:
   - "Total Points" increases
   - "Questions Asked" increases
   - Points and question counts match API response
```

---

### Feature 4: Leaderboard

**Test Case 1: View Leaderboard**

```
1. In dashboard, click "Leaderboard" tab
2. Should see table with:
   - Rank column
   - Username column
   - Points column
   - Quizzes Taken column
3. Current user should appear in list
```

**Test Case 2: Leaderboard Updates**

```
1. Note your current rank and points
2. Complete a quiz
3. Go back to leaderboard
4. Expected: Points updated, rank may change
```

---

## API Testing with cURL

### Register User
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "curl_user",
    "email": "curl@test.com",
    "password": "Test@123",
    "class": "11"
  }'
```

### Login User
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "curl_user",
    "password": "Test@123"
  }'
```

### Get Quiz Topics
```bash
curl "http://localhost:5000/api/quiz/topics?session_token=YOUR_TOKEN&subject=physics&standard=11"
```

### Generate Quiz
```bash
curl -X POST http://localhost:5000/api/quiz/generate \
  -H "Content-Type: application/json" \
  -d '{
    "session_token": "YOUR_TOKEN",
    "subject": "physics",
    "standard": "11",
    "chapter_id": 0,
    "num_questions": 5
  }'
```

### Submit Quiz
```bash
curl -X POST http://localhost:5000/api/quiz/submit \
  -H "Content-Type: application/json" \
  -d '{
    "session_token": "YOUR_TOKEN",
    "quiz_id": "quiz_physics_11_0_123456",
    "answers": [
      {"question_id": 0, "selected_option": 0},
      {"question_id": 1, "selected_option": 1},
      {"question_id": 2, "selected_option": 2},
      {"question_id": 3, "selected_option": 3},
      {"question_id": 4, "selected_option": 0}
    ]
  }'
```

---

## Troubleshooting

### Issue: "Session token not found" error
**Solution:**
- Check if you're logged in
- Clear browser localStorage: `localStorage.clear()` in console
- Log out and log back in

### Issue: "No topics found for physics class 11"
**Solution:**
- Verify NCERT database is loaded: `from backend.ai_logic.ncert_database import NCERT_DATABASE`
- Check if subject name is lowercase: "physics" not "Physics"

### Issue: Quiz not displaying questions
**Solution:**
- Check browser console for errors (F12 → Console)
- Verify session token is valid: Check leaderboard loads
- Reload page and try again

### Issue: Points not updating after quiz
**Solution:**
- Submit quiz successfully first
- Wait 1-2 seconds for stats to refresh
- Refresh dashboard page to see updated points

### Issue: Can't login after registration
**Solution:**
- Make sure you're using correct username (not email)
- Password must match exactly (case-sensitive)
- Try registering with a new username

---

## Performance Tips

### For Better Performance:

1. **Database Optimization:**
   - Current: In-memory dictionaries
   - Recommended: SQLite for small deployments, PostgreSQL for production

2. **Caching:**
   - Cache quiz topics list for faster loading
   - Cache leaderboard data

3. **Frontend:**
   - Use service workers for offline support
   - Lazy load quiz questions
   - Compress images

---

## Development Notes

### Adding New NCERT Content:

To add more chapters to the NCERT database, edit `backend/ai_logic/ncert_database.py`:

```python
PHYSICS_11_CHAPTERS = [
    {
        'id': 0,
        'name': 'Kinematics',
        'topics': ['Motion in 1D', 'Motion in 2D', ...],
        'key_concepts': ['Displacement', 'Velocity', ...]
    },
    # Add more chapters here
]
```

### Adding New Question Types:

In `backend/ai_logic/dynamic_quiz_generator.py`, add to `QUESTION_TEMPLATES`:

```python
QUESTION_TEMPLATES = {
    'physics': {
        'your_new_type': [
            'Your question template with {concept} and {topic}',
            # Add more templates
        ]
    }
}
```

---

## Database Schema (Future)

When moving to SQL database:

```sql
-- Users table
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username VARCHAR UNIQUE,
    email VARCHAR UNIQUE,
    password_hash VARCHAR,
    class INTEGER,
    created_at TIMESTAMP,
    last_login TIMESTAMP
);

-- Quizzes table
CREATE TABLE quizzes (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    subject VARCHAR,
    standard INTEGER,
    chapter_id INTEGER,
    total_questions INTEGER,
    correct_answers INTEGER,
    points_earned INTEGER,
    created_at TIMESTAMP
);

-- User stats table
CREATE TABLE user_stats (
    user_id INTEGER PRIMARY KEY,
    total_questions INTEGER,
    total_points INTEGER,
    current_streak INTEGER,
    longest_streak INTEGER,
    quizzes_taken INTEGER
);
```

---

## Deployment Checklist

- [ ] Change `app.secret_key` to secure random value
- [ ] Set `SESSION_COOKIE_SECURE = True` (with HTTPS)
- [ ] Switch to bcrypt for password hashing
- [ ] Move to production database (PostgreSQL)
- [ ] Set up environment variables (.env file)
- [ ] Enable CORS only for frontend domain
- [ ] Set up logging and monitoring
- [ ] Test all endpoints with production data
- [ ] Set up CI/CD pipeline
- [ ] Configure SSL/TLS certificates

---

## Support & Documentation

For detailed API documentation, see: `IMPLEMENTATION_SUMMARY.md`

For code examples and usage patterns, see module docstrings in:
- `backend/ai_logic/ncert_database.py`
- `backend/ai_logic/dynamic_quiz_generator.py`
- `backend/user_auth.py`

---

**Last Updated:** 2025
**Version:** 1.0.0
