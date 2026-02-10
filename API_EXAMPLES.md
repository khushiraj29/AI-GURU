# API Request-Response Examples

## Authentication APIs

### 1. Register User

**Endpoint:** `POST /api/auth/register`

**Request:**
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "student123",
    "password": "Secure@123",
    "email": "student@example.com",
    "class": "11"
  }'
```

**Success Response (201):**
```json
{
  "success": true,
  "message": "Registration successful. Please login.",
  "username": "student123"
}
```

**Error Response (400):**
```json
{
  "success": false,
  "error": "Username already exists"
}
```

---

### 2. Login User

**Endpoint:** `POST /api/auth/login`

**Request:**
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "student123",
    "password": "Secure@123"
  }'
```

**Success Response (200):**
```json
{
  "success": true,
  "message": "Login successful",
  "session_token": "abc123def456ghi789",
  "username": "student123",
  "profile": {
    "username": "student123",
    "email": "student@example.com",
    "name": "Student",
    "class": "11",
    "subject_interests": ["physics"],
    "created_at": "2025-01-15T10:30:00",
    "last_login": "2025-01-15T14:45:00",
    "stats": {
      "total_questions": 0,
      "total_points": 0,
      "current_streak": 0,
      "longest_streak": 0,
      "quizzes_taken": 0,
      "avg_quiz_score": 0
    }
  }
}
```

**Error Response (401):**
```json
{
  "success": false,
  "error": "Invalid username or password"
}
```

---

### 3. Verify Session

**Endpoint:** `GET /api/auth/verify`

**Request:**
```bash
curl "http://localhost:5000/api/auth/verify?session_token=abc123def456ghi789"
```

**Success Response (200):**
```json
{
  "success": true,
  "username": "student123",
  "profile": {
    "username": "student123",
    "name": "Student",
    "class": "11",
    "stats": {
      "total_questions": 15,
      "total_points": 125,
      "quizzes_taken": 3
    }
  }
}
```

**Error Response (401):**
```json
{
  "success": false,
  "error": "Invalid or expired session"
}
```

---

### 4. Logout User

**Endpoint:** `POST /api/auth/logout`

**Request:**
```bash
curl -X POST http://localhost:5000/api/auth/logout \
  -H "Content-Type: application/json" \
  -d '{
    "session_token": "abc123def456ghi789"
  }'
```

**Response (200):**
```json
{
  "success": true,
  "message": "Logout successful"
}
```

---

### 5. Get Leaderboard

**Endpoint:** `GET /api/auth/leaderboard`

**Request:**
```bash
curl "http://localhost:5000/api/auth/leaderboard?session_token=abc123def456ghi789"
```

**Response (200):**
```json
{
  "success": true,
  "leaderboard": [
    {
      "username": "topstudent",
      "name": "Top Student",
      "stats": {
        "total_points": 5000,
        "quizzes_taken": 50,
        "current_streak": 15,
        "longest_streak": 30
      }
    },
    {
      "username": "student123",
      "name": "Student",
      "stats": {
        "total_points": 2500,
        "quizzes_taken": 25,
        "current_streak": 5,
        "longest_streak": 10
      }
    },
    {
      "username": "newstudent",
      "name": "New Student",
      "stats": {
        "total_points": 500,
        "quizzes_taken": 5,
        "current_streak": 3,
        "longest_streak": 3
      }
    }
  ]
}
```

---

## Quiz Generation APIs

### 1. Get Available Subjects

**Endpoint:** `GET /api/quiz/subjects`

**Request:**
```bash
curl "http://localhost:5000/api/quiz/subjects?session_token=abc123def456ghi789"
```

**Response (200):**
```json
{
  "success": true,
  "subjects": {
    "physics": {
      "name": "Physics",
      "standards": ["11", "12"],
      "description": "NCERT Physics curriculum"
    },
    "chemistry": {
      "name": "Chemistry",
      "standards": ["11", "12"],
      "description": "NCERT Chemistry curriculum"
    },
    "mathematics": {
      "name": "Mathematics",
      "standards": ["11", "12"],
      "description": "NCERT Mathematics curriculum"
    }
  }
}
```

---

### 2. Get Topics for Subject

**Endpoint:** `GET /api/quiz/topics`

**Request:**
```bash
curl "http://localhost:5000/api/quiz/topics?session_token=abc123def456ghi789&subject=physics&standard=11"
```

**Response (200):**
```json
{
  "success": true,
  "subject": "physics",
  "standard": "11",
  "chapters": [
    {
      "id": 0,
      "name": "Kinematics",
      "topics": [
        "Motion in 1D",
        "Motion in 2D",
        "Graphs of motion",
        "Equations of motion",
        "Relative velocity"
      ]
    },
    {
      "id": 1,
      "name": "Newton's Laws",
      "topics": [
        "First Law of Motion",
        "Second Law of Motion",
        "Third Law of Motion",
        "Application of laws",
        "Friction"
      ]
    }
  ],
  "total_chapters": 10
}
```

---

### 3. Generate Quiz

**Endpoint:** `POST /api/quiz/generate`

**Request:**
```bash
curl -X POST http://localhost:5000/api/quiz/generate \
  -H "Content-Type: application/json" \
  -d '{
    "session_token": "abc123def456ghi789",
    "subject": "physics",
    "standard": "11",
    "chapter_id": 0,
    "num_questions": 5,
    "difficulty": "mixed"
  }'
```

**Response (200):**
```json
{
  "success": true,
  "quiz_id": "quiz_physics_11_0_1705327200",
  "subject": "physics",
  "standard": "11",
  "total_questions": 5,
  "questions": [
    {
      "id": 0,
      "chapter": 0,
      "topic": "Motion in 1D",
      "question": "What is the definition of displacement?",
      "options": [
        "Change in position from one point to another",
        "Total distance traveled by an object",
        "The velocity of an object at any instant",
        "The speed of an object over a period of time"
      ],
      "correct_answer": 0,
      "difficulty": "easy",
      "points": 5,
      "explanation": "Displacement is the change in position from one point to another",
      "subject": "physics",
      "standard": "11"
    },
    {
      "id": 1,
      "chapter": 0,
      "topic": "Equations of motion",
      "question": "A car accelerates uniformly from rest. If it travels 50m in the first 5 seconds, what is its acceleration?",
      "options": [
        "2 m/s²",
        "4 m/s²",
        "5 m/s²",
        "10 m/s²"
      ],
      "correct_answer": 1,
      "difficulty": "medium",
      "points": 10,
      "explanation": "Using s = ut + ½at², where u=0, s=50, t=5: 50 = 0 + ½a(25), so a = 4 m/s²",
      "subject": "physics",
      "standard": "11"
    },
    {
      "id": 2,
      "chapter": 0,
      "topic": "Motion in 2D",
      "question": "A projectile is launched at 45° with initial velocity 20 m/s. What is the range? (g = 10 m/s²)",
      "options": [
        "20m",
        "30m",
        "40m",
        "50m"
      ],
      "correct_answer": 3,
      "difficulty": "hard",
      "points": 15,
      "explanation": "Range = u²sin(2θ)/g = 400 × sin(90°)/10 = 40m (Note: sin(90°) = 1, so Range = 40m)",
      "subject": "physics",
      "standard": "11"
    },
    {
      "id": 3,
      "chapter": 0,
      "topic": "Graphs of motion",
      "question": "In a velocity-time graph, what does the area under the curve represent?",
      "options": [
        "Speed",
        "Displacement",
        "Acceleration",
        "Time"
      ],
      "correct_answer": 1,
      "difficulty": "easy",
      "points": 5,
      "explanation": "The area under a v-t graph represents displacement",
      "subject": "physics",
      "standard": "11"
    },
    {
      "id": 4,
      "chapter": 0,
      "topic": "Relative velocity",
      "question": "Two cars are moving in the same direction. Car A has velocity 60 km/h and Car B has velocity 40 km/h. What is the relative velocity of B with respect to A?",
      "options": [
        "-20 km/h",
        "20 km/h",
        "-100 km/h",
        "100 km/h"
      ],
      "correct_answer": 0,
      "difficulty": "medium",
      "points": 10,
      "explanation": "Relative velocity = 40 - 60 = -20 km/h (B is slower than A)",
      "subject": "physics",
      "standard": "11"
    }
  ]
}
```

---

### 4. Submit Quiz

**Endpoint:** `POST /api/quiz/submit`

**Request:**
```bash
curl -X POST http://localhost:5000/api/quiz/submit \
  -H "Content-Type: application/json" \
  -d '{
    "session_token": "abc123def456ghi789",
    "quiz_id": "quiz_physics_11_0_1705327200",
    "answers": [
      {"question_id": 0, "selected_option": 0},
      {"question_id": 1, "selected_option": 1},
      {"question_id": 2, "selected_option": 2},
      {"question_id": 3, "selected_option": 1},
      {"question_id": 4, "selected_option": 0}
    ]
  }'
```

**Response (200):**
```json
{
  "success": true,
  "quiz_id": "quiz_physics_11_0_1705327200",
  "correct_answers": 4,
  "total_questions": 5,
  "total_points": 45,
  "percentage": 80.0,
  "question_results": [
    {
      "question_id": 0,
      "is_correct": true,
      "points": 5
    },
    {
      "question_id": 1,
      "is_correct": true,
      "points": 10
    },
    {
      "question_id": 2,
      "is_correct": false,
      "points": 0
    },
    {
      "question_id": 3,
      "is_correct": true,
      "points": 5
    },
    {
      "question_id": 4,
      "is_correct": true,
      "points": 10
    }
  ],
  "message": "Quiz completed! You got 4/5 correct."
}
```

---

### 5. Get Quiz Statistics

**Endpoint:** `GET /api/quiz/stats`

**Request:**
```bash
curl "http://localhost:5000/api/quiz/stats?session_token=abc123def456ghi789"
```

**Response (200):**
```json
{
  "success": true,
  "stats": {
    "username": "student123",
    "total_questions_attempted": 25,
    "total_points": 200,
    "quizzes_taken": 5,
    "current_streak": 3,
    "longest_streak": 7,
    "average_quiz_score": 75.5
  }
}
```

---

## Error Response Examples

### 401 - Unauthorized (Invalid Session)
```json
{
  "success": false,
  "error": "Invalid or expired session"
}
```

### 400 - Bad Request (Missing Parameters)
```json
{
  "success": false,
  "error": "Subject and standard required"
}
```

### 404 - Not Found (Invalid Topic)
```json
{
  "success": false,
  "error": "No topics found for physics class 11"
}
```

### 500 - Server Error
```json
{
  "success": false,
  "error": "Failed to generate quiz"
}
```

---

## HTTP Status Codes

| Code | Meaning | Example |
|------|---------|---------|
| 200 | OK | Successful GET/PUT request |
| 201 | Created | User registered successfully |
| 400 | Bad Request | Missing required parameters |
| 401 | Unauthorized | Invalid session token |
| 404 | Not Found | Topic/resource doesn't exist |
| 500 | Server Error | Internal server error |

---

## Rate Limiting & Best Practices

### Recommended Limits:
- Login: 5 attempts per minute
- Quiz generation: 100 quizzes per day
- Profile updates: 10 per minute

### Best Practices:
1. Store session token in localStorage
2. Send token with all authenticated requests
3. Handle 401 errors by redirecting to login
4. Implement request timeout (30 seconds)
5. Cache quiz topics for 1 hour
6. Validate input on client side

---

## Testing with Postman

1. **Import Collection:** Use the API examples above
2. **Set Variables:**
   - `base_url`: http://localhost:5000
   - `session_token`: (obtained from login)
   - `subject`: physics
   - `standard`: 11

3. **Test Sequence:**
   - Register → Get session token
   - Login → Get new session token
   - Get subjects
   - Get topics
   - Generate quiz
   - Submit quiz
   - Check stats
   - Get leaderboard
   - Logout

---

**Last Updated:** 2025  
**Version:** 1.0.0
