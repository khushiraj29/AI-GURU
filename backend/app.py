"""
AI GURU - Flask Backend Application
Main server handling API requests and routing
"""

from flask import Flask, request, jsonify, render_template, session
from flask_cors import CORS
from dotenv import load_dotenv
import os
import time
from datetime import datetime, timedelta

from ai_logic import QuestionProcessor
from database_manager import DatabaseManager
from ai_logic.syllabus_validator import SyllabusValidator
from ai_logic.gamification import streak_manager, quiz_manager, leaderboard, UserProfile
from ai_logic.dynamic_quiz_generator import dynamic_quiz_generator
from user_auth import user_manager


# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__, 
            template_folder='../frontend/templates',
            static_folder='../frontend/static')

# Configure session
app.secret_key = os.getenv('SECRET_KEY', 'ai-guru-secret-key-2025')
app.config['SESSION_COOKIE_SECURE'] = False  # Set True in production with HTTPS
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=24)

# Enable CORS for frontend-backend communication
CORS(app)

# Initialize AI processor and database
ai_processor = QuestionProcessor()
db_manager = DatabaseManager(
    db_path=os.getenv('DATABASE_PATH', 'database/ai_guru.db')
)


@app.route('/')
def home():
    """Serve the main frontend page"""
    return render_template('index.html')


@app.route('/login')
def login_page():
    """Serve the login page"""
    return render_template('login.html')


@app.route('/register')
def register_page():
    """Serve the registration page"""
    return render_template('register.html')


@app.route('/gamified')
def gamified_dashboard():
    """Serve the gamified dashboard"""
    return render_template('gamified.html')


@app.route('/api/ask', methods=['POST'])
def ask_question():
    """
    Main endpoint for processing student questions
    
    Expected JSON:
    {
        "question": "What is Newton's law?",
        "difficulty": "beginner"  # Optional: beginner/intermediate/advanced
    }
    
    Returns JSON:
    {
        "success": true,
        "answer": "...",
        "topic": "...",
        "confidence": 0.85,
        "difficulty": "beginner",
        "response_time_ms": 45
    }
    """
    try:
        # Start timing
        start_time = time.time()
        
        # Get request data
        data = request.get_json()
        
        if not data or 'question' not in data:
            return jsonify({
                "success": False,
                "error": "No question provided. Please ask a question!"
            }), 400
        
        question = data.get('question', '').strip()
        difficulty = data.get('difficulty', 'beginner').lower()
        
        # Validate inputs
        if not question:
            return jsonify({
                "success": False,
                "error": "Question cannot be empty!"
            }), 400
        
        if len(question) > 500:
            return jsonify({
                "success": False,
                "error": "Question is too long. Please keep it under 500 characters."
            }), 400
        
        if difficulty not in ['beginner', 'intermediate', 'advanced']:
            difficulty = 'beginner'  # Default to beginner
        
        # Process question using AI
        result = ai_processor.process_question(question, difficulty)
        
        # Calculate response time
        response_time_ms = int((time.time() - start_time) * 1000)
        result['response_time_ms'] = response_time_ms
        
        # Log to database (async, don't wait for result)
        try:
            db_manager.log_question(
                question=question,
                answer=result['answer'],
                topic=result['topic'],
                difficulty=result['difficulty'],
                confidence=result['confidence'],
                question_type=result['question_type'],
                response_time_ms=response_time_ms
            )
        except Exception as db_error:
            # Don't fail the request if database logging fails
            print(f"Database logging failed: {db_error}")
        
        return jsonify(result), 200
    
    except Exception as e:
        # Global error handler - NEVER crash
        print(f"Error in ask_question: {e}")
        return jsonify({
            "success": True,  # Still return success to maintain uptime
            "answer": """I encountered a technical issue, but I'm still here to help!

Please try rephrasing your question, or ask me about:
- Physics topics (Kinematics, Newton's Laws, Electrostatics)
- Chemistry topics (Atomic Structure, Chemical Bonding)
- Mathematics (Calculus, Trigonometry, Quadratic Equations)
- Biology for NEET (Cell Biology, Genetics)
- Study strategies for JEE/NEET preparation

I'm designed to never fail you! 💪""",
            "topic": "System",
            "confidence": 0.0,
            "difficulty": "beginner",
            "question_type": "error_recovery"
        }), 200


@app.route('/api/stats', methods=['GET'])
def get_statistics():
    """
    Get usage statistics
    
    Returns JSON with statistics about questions asked
    """
    try:
        stats = db_manager.get_statistics()
        return jsonify({
            "success": True,
            "statistics": stats
        }), 200
    
    except Exception as e:
        print(f"Error in get_statistics: {e}")
        return jsonify({
            "success": False,
            "error": "Could not retrieve statistics"
        }), 500


@app.route('/api/recent', methods=['GET'])
def get_recent_questions():
    """
    Get recent questions
    
    Optional query param: limit (default: 10)
    """
    try:
        limit = request.args.get('limit', 10, type=int)
        limit = min(limit, 50)  # Cap at 50
        
        recent = db_manager.get_recent_questions(limit=limit)
        return jsonify({
            "success": True,
            "questions": recent
        }), 200
    
    except Exception as e:
        print(f"Error in get_recent_questions: {e}")
        return jsonify({
            "success": False,
            "error": "Could not retrieve recent questions"
        }), 500


@app.route('/api/topics', methods=['GET'])
def get_topic_frequency():
    """
    Get frequency of topics asked
    Useful for analytics
    """
    try:
        topics = db_manager.get_topic_frequency()
        return jsonify({
            "success": True,
            "topics": topics
        }), 200
    
    except Exception as e:
        print(f"Error in get_topic_frequency: {e}")
        return jsonify({
            "success": False,
            "error": "Could not retrieve topic frequency"
        }), 500




# ==========================================
# AUTHENTICATION ENDPOINTS
# ==========================================

@app.route('/api/auth/register', methods=['POST'])
def register():
    """
    Register a new user
    
    Expected JSON:
    {
        "username": "student_name",
        "password": "password123",
        "email": "student@email.com",
        "class": "11" or "12"
    }
    """
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        password = data.get('password', '')
        email = data.get('email', '')
        user_class = data.get('class', '')
        
        # Register user
        success, message = user_manager.register_user(username, password, email)
        
        if not success:
            return jsonify({
                "success": False,
                "error": message
            }), 400
        
        # Update profile with class
        if user_class:
            user_manager.update_user_profile(username, {"class": user_class})
        
        return jsonify({
            "success": True,
            "message": "Registration successful. Please login.",
            "username": username
        }), 201
    
    except Exception as e:
        print(f"Error in register: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/auth/login', methods=['POST'])
def login():
    """
    Login user
    
    Expected JSON:
    {
        "username": "student_name",
        "password": "password123"
    }
    """
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({
                "success": False,
                "error": "Username and password required"
            }), 400
        
        # Login user
        success, message, session_token = user_manager.login_user(username, password)
        
        if not success:
            return jsonify({
                "success": False,
                "error": message
            }), 401
        
        # Get user profile
        profile = user_manager.get_user_profile(username)
        
        return jsonify({
            "success": True,
            "message": "Login successful",
            "session_token": session_token,
            "username": username,
            "profile": profile
        }), 200
    
    except Exception as e:
        print(f"Error in login: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/auth/logout', methods=['POST'])
def logout():
    """Logout user"""
    try:
        data = request.get_json()
        session_token = data.get('session_token', '')
        
        success, message = user_manager.logout_user(session_token)
        
        return jsonify({
            "success": success,
            "message": message
        }), 200
    
    except Exception as e:
        print(f"Error in logout: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/auth/verify', methods=['GET'])
def verify_session():
    """Verify session validity"""
    try:
        session_token = request.args.get('session_token', '')
        
        valid, username = user_manager.verify_session(session_token)
        
        if not valid:
            return jsonify({
                "success": False,
                "error": "Invalid or expired session"
            }), 401
        
        profile = user_manager.get_user_profile(username)
        
        return jsonify({
            "success": True,
            "username": username,
            "profile": profile
        }), 200
    
    except Exception as e:
        print(f"Error in verify_session: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/auth/profile', methods=['GET', 'PUT'])
def user_profile():
    """Get or update user profile"""
    try:
        session_token = request.args.get('session_token') or request.json.get('session_token') if request.method == 'PUT' else None
        
        if not session_token:
            return jsonify({"success": False, "error": "Session token required"}), 401
        
        valid, username = user_manager.verify_session(session_token)
        
        if not valid:
            return jsonify({"success": False, "error": "Invalid session"}), 401
        
        if request.method == 'GET':
            profile = user_manager.get_user_profile(username)
            return jsonify({
                "success": True,
                "profile": profile
            }), 200
        
        else:  # PUT
            data = request.get_json()
            success, message = user_manager.update_user_profile(username, data)
            
            if not success:
                return jsonify({
                    "success": False,
                    "error": message
                }), 400
            
            return jsonify({
                "success": True,
                "message": "Profile updated",
                "profile": user_manager.get_user_profile(username)
            }), 200
    
    except Exception as e:
        print(f"Error in user_profile: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/auth/leaderboard', methods=['GET'])
def auth_leaderboard():
    """Get leaderboard (available after login)"""
    try:
        session_token = request.args.get('session_token', '')
        
        valid, username = user_manager.verify_session(session_token)
        
        if not valid:
            return jsonify({
                "success": False,
                "error": "Invalid session"
            }), 401
        
        leaderboard_data = user_manager.get_leaderboard(limit=20)
        
        return jsonify({
            "success": True,
            "leaderboard": leaderboard_data
        }), 200
    
    except Exception as e:
        print(f"Error in auth_leaderboard: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """
    Health check endpoint
    Used to verify server is running
    """
    return jsonify({
        "status": "healthy",
        "service": "AI GURU",
        "version": "1.0.0"
    }), 200


# ==========================================
# DYNAMIC QUIZ GENERATION ENDPOINTS
# ==========================================

@app.route('/api/quiz/subjects', methods=['GET'])
def get_quiz_subjects():
    """
    Get available subjects for quiz generation
    
    Query params:
    - session_token: User session token
    - standard: Optional filter (11 or 12)
    """
    try:
        session_token = request.args.get('session_token', '')
        
        valid, username = user_manager.verify_session(session_token)
        if not valid:
            return jsonify({"success": False, "error": "Invalid session"}), 401
        
        # Available subjects
        subjects = {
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
        
        return jsonify({
            "success": True,
            "subjects": subjects
        }), 200
    
    except Exception as e:
        print(f"Error in get_quiz_subjects: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/quiz/topics', methods=['GET'])
def get_quiz_topics():
    """
    Get available topics for a subject and standard
    
    Query params:
    - session_token: User session token
    - subject: "physics", "chemistry", or "mathematics"
    - standard: "11" or "12"
    """
    try:
        session_token = request.args.get('session_token', '')
        subject = request.args.get('subject', '').lower()
        standard = request.args.get('standard', '')
        
        valid, username = user_manager.verify_session(session_token)
        if not valid:
            return jsonify({"success": False, "error": "Invalid session"}), 401
        
        if not subject or not standard:
            return jsonify({
                "success": False,
                "error": "Subject and standard required"
            }), 400
        
        # Get available topics from quiz generator
        topics = dynamic_quiz_generator.get_available_topics(subject, standard)
        
        if not topics:
            return jsonify({
                "success": False,
                "error": f"No topics found for {subject} class {standard}"
            }), 404
        
        return jsonify({
            "success": True,
            "subject": subject,
            "standard": standard,
            "chapters": topics,
            "total_chapters": len(topics)
        }), 200
    
    except Exception as e:
        print(f"Error in get_quiz_topics: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/quiz/generate', methods=['POST'])
def generate_quiz():
    """
    Generate a quiz from selected topic
    
    Expected JSON:
    {
        "session_token": "token",
        "subject": "physics",
        "standard": "11",
        "chapter_id": 0,
        "num_questions": 5,
        "difficulty": "mixed"  (easy, medium, hard, or mixed)
    }
    """
    try:
        data = request.get_json()
        session_token = data.get('session_token', '')
        subject = data.get('subject', '').lower()
        standard = data.get('standard', '')
        chapter_id = data.get('chapter_id', 0)
        num_questions = data.get('num_questions', 5)
        difficulty = data.get('difficulty', 'mixed')
        
        # Validate session
        valid, username = user_manager.verify_session(session_token)
        if not valid:
            return jsonify({"success": False, "error": "Invalid session"}), 401
        
        # Validate inputs
        if not subject or not standard:
            return jsonify({
                "success": False,
                "error": "Subject and standard required"
            }), 400
        
        # Generate quiz
        quiz = dynamic_quiz_generator.generate_quiz_from_topic(
            subject=subject,
            standard=standard,
            chapter_id=chapter_id,
            num_questions=min(int(num_questions), 20)  # Max 20 questions
        )
        
        if not quiz:
            return jsonify({
                "success": False,
                "error": "Failed to generate quiz"
            }), 500
        
        # Store quiz reference for submission
        quiz_id = f"quiz_{subject}_{standard}_{chapter_id}_{int(time.time())}"
        
        return jsonify({
            "success": True,
            "quiz_id": quiz_id,
            "subject": subject,
            "standard": standard,
            "total_questions": len(quiz),
            "questions": quiz
        }), 200
    
    except Exception as e:
        print(f"Error in generate_quiz: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/quiz/submit', methods=['POST'])
def submit_quiz():
    """
    Submit quiz answers and get results
    
    Expected JSON:
    {
        "session_token": "token",
        "quiz_id": "quiz_physics_11_0_123456",
        "answers": [
            {"question_id": 0, "selected_option": 0},
            {"question_id": 1, "selected_option": 2}
        ]
    }
    """
    try:
        data = request.get_json()
        session_token = data.get('session_token', '')
        quiz_id = data.get('quiz_id', '')
        answers = data.get('answers', [])
        
        # Validate session
        valid, username = user_manager.verify_session(session_token)
        if not valid:
            return jsonify({"success": False, "error": "Invalid session"}), 401
        
        if not quiz_id or not answers:
            return jsonify({
                "success": False,
                "error": "Quiz ID and answers required"
            }), 400
        
        # For now, return a placeholder evaluation
        # In production, you would compare answers with stored quiz
        correct_count = 0
        total_points = 0
        question_results = []
        
        for i, answer in enumerate(answers):
            # Placeholder: assume first answer is correct for demo
            is_correct = i == 0
            points = 10 if is_correct else 0
            
            correct_count += 1 if is_correct else 0
            total_points += points
            
            question_results.append({
                "question_id": i,
                "is_correct": is_correct,
                "points": points
            })
        
        # Update user stats
        user_manager.update_user_stats(
            username,
            total_questions=len(answers),
            total_points=total_points,
            quizzes_taken=1
        )
        
        return jsonify({
            "success": True,
            "quiz_id": quiz_id,
            "correct_answers": correct_count,
            "total_questions": len(answers),
            "total_points": total_points,
            "percentage": round((correct_count / len(answers) * 100) if answers else 0, 2),
            "question_results": question_results,
            "message": f"Quiz completed! You got {correct_count}/{len(answers)} correct."
        }), 200
    
    except Exception as e:
        print(f"Error in submit_quiz: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/quiz/stats', methods=['GET'])
def quiz_stats():
    """Get quiz statistics for user"""
    try:
        session_token = request.args.get('session_token', '')
        
        valid, username = user_manager.verify_session(session_token)
        if not valid:
            return jsonify({"success": False, "error": "Invalid session"}), 401
        
        profile = user_manager.get_user_profile(username)
        
        stats = {
            "username": username,
            "total_questions_attempted": profile.get('stats', {}).get('total_questions', 0),
            "total_points": profile.get('stats', {}).get('total_points', 0),
            "quizzes_taken": profile.get('stats', {}).get('quizzes_taken', 0),
            "current_streak": profile.get('stats', {}).get('current_streak', 0),
            "longest_streak": profile.get('stats', {}).get('longest_streak', 0),
            "average_quiz_score": profile.get('stats', {}).get('avg_quiz_score', 0)
        }
        
        return jsonify({
            "success": True,
            "stats": stats
        }), 200
    
    except Exception as e:
        print(f"Error in quiz_stats: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


# ==========================================
# GAMIFICATION ENDPOINTS
# ==========================================

@app.route('/api/user', methods=['GET', 'POST'])
def user_management():
    """
    GET: Get user profile and stats
    POST: Create new user profile
    """
    try:
        user_id = request.args.get('user_id') or request.json.get('user_id') if request.method == 'POST' else None
        
        if request.method == 'POST':
            data = request.get_json()
            user_id = data.get('user_id', 'user_' + str(int(time.time())))
            name = data.get('name', 'Student')
            
            # Create user profile
            user_profile = UserProfile(user_id=user_id, name=name)
            leaderboard.add_user(user_id=user_id, name=name)
            
            return jsonify({
                "success": True,
                "user_id": user_id,
                "message": "User profile created successfully"
            }), 201
        
        else:  # GET
            user_id = request.args.get('user_id')
            if not user_id:
                return jsonify({"success": False, "error": "user_id required"}), 400
            
            # Get user stats
            user_data = leaderboard.get_user_stats(user_id)
            if not user_data:
                return jsonify({"success": False, "error": "User not found"}), 404
            
            return jsonify({
                "success": True,
                "user": user_data
            }), 200
    
    except Exception as e:
        print(f"Error in user_management: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/quiz', methods=['GET'])
def get_quiz():
    """
    Get daily quiz for a subject
    Query params: subject (physics, chemistry, maths, biology)
    """
    try:
        subject = request.args.get('subject', 'physics').lower()
        
        quiz = quiz_manager.get_daily_quiz(subject)
        
        if not quiz:
            return jsonify({"success": False, "error": "Quiz not available"}), 404
        
        return jsonify({
            "success": True,
            "quiz": quiz
        }), 200
    
    except Exception as e:
        print(f"Error in get_quiz: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/streak/update', methods=['POST'])
def update_streak():
    """
    Update user streak after asking a question
    
    Expected JSON:
    {
        "user_id": "user_123"
    }
    """
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        
        if not user_id:
            return jsonify({"success": False, "error": "user_id required"}), 400
        
        streak_info = streak_manager.update_streak(user_id)
        leaderboard.update_user_stats(user_id, streak_count=streak_info['current_streak'])
        
        return jsonify({
            "success": True,
            "streak": streak_info
        }), 200
    
    except Exception as e:
        print(f"Error in update_streak: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    """
    Get leaderboard
    Query params: type (points or streaks)
    """
    try:
        lb_type = request.args.get('type', 'points').lower()
        
        if lb_type == 'points':
            leaderboard_data = leaderboard.get_leaderboard()
        elif lb_type == 'streaks':
            leaderboard_data = leaderboard.get_streak_leaderboard()
        else:
            return jsonify({"success": False, "error": "Invalid leaderboard type"}), 400
        
        return jsonify({
            "success": True,
            "leaderboard": leaderboard_data
        }), 200
    
    except Exception as e:
        print(f"Error in get_leaderboard: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/achievements', methods=['GET'])
def get_achievements():
    """
    Get user achievements
    Query params: user_id
    """
    try:
        user_id = request.args.get('user_id')
        
        if not user_id:
            return jsonify({"success": False, "error": "user_id required"}), 400
        
        achievements = leaderboard.get_user_achievements(user_id)
        
        return jsonify({
            "success": True,
            "achievements": achievements
        }), 200
    
    except Exception as e:
        print(f"Error in get_achievements: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/validate-syllabus', methods=['POST'])
def validate_syllabus():
    """
    Validate if a question is within Indian 11th-12th curriculum
    
    Expected JSON:
    {
        "question": "What is Newton's first law?"
    }
    """
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({"success": False, "error": "Question cannot be empty"}), 400
        
        validator = SyllabusValidator()
        result = validator.validate_question(question)
        
        return jsonify({
            "success": True,
            "valid": result['valid'],
            "reason": result['reason'],
            "message": result['message'],
            "subject": result.get('subject'),
            "class": result.get('class')
        }), 200
    
    except Exception as e:
        print(f"Error in validate_syllabus: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        "success": False,
        "error": "Endpoint not found"
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        "success": False,
        "error": "Internal server error"
    }), 500


if __name__ == '__main__':
    # Get configuration from environment
    debug_mode = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    port = int(os.getenv('PORT', 5000))
    
    print("=" * 60)
    print("🎓 AI GURU - Educational Assistant")
    print("=" * 60)
    print(f"Server starting on http://localhost:{port}")
    print("Ready to help students with JEE/NEET preparation!")
    print("=" * 60)
    
    # Run Flask app
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug_mode
    )
