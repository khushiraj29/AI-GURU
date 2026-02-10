"""
AI GURU - User Authentication Module
Handles login, registration, and session management
"""

import hashlib
import secrets
from datetime import datetime, timedelta
from typing import Dict, Optional, Tuple

class UserManager:
    """Manage user authentication and profiles"""
    
    def __init__(self):
        self.users = {}  # username -> user_data
        self.sessions = {}  # session_token -> user_info
        self.session_timeout = timedelta(hours=24)
    
    def register_user(self, username: str, password: str, email: str = "") -> Tuple[bool, str]:
        """
        Register a new user
        
        Returns:
            (success, message)
        """
        # Validation
        if len(username) < 3:
            return False, "Username must be at least 3 characters"
        
        if len(password) < 6:
            return False, "Password must be at least 6 characters"
        
        if username in self.users:
            return False, "Username already exists"
        
        # Create user
        user_data = {
            "username": username,
            "password_hash": self._hash_password(password),
            "email": email,
            "created_at": datetime.now().isoformat(),
            "last_login": None,
            "profile": {
                "name": username,
                "class": None,
                "subject_interests": [],
                "avatar": "default"
            },
            "stats": {
                "total_questions": 0,
                "total_points": 0,
                "current_streak": 0,
                "longest_streak": 0,
                "quizzes_taken": 0,
                "avg_quiz_score": 0
            },
            "preferences": {
                "theme": "dark",
                "notifications": True,
                "difficulty_level": "beginner"
            }
        }
        
        self.users[username] = user_data
        return True, "Registration successful"
    
    def login_user(self, username: str, password: str) -> Tuple[bool, str, Optional[str]]:
        """
        Login user
        
        Returns:
            (success, message, session_token)
        """
        if username not in self.users:
            return False, "Invalid username or password", None
        
        user = self.users[username]
        
        if not self._verify_password(password, user["password_hash"]):
            return False, "Invalid username or password", None
        
        # Create session
        session_token = secrets.token_urlsafe(32)
        self.sessions[session_token] = {
            "username": username,
            "created_at": datetime.now(),
            "last_activity": datetime.now()
        }
        
        # Update last login
        user["last_login"] = datetime.now().isoformat()
        
        return True, "Login successful", session_token
    
    def logout_user(self, session_token: str) -> Tuple[bool, str]:
        """Logout user"""
        if session_token in self.sessions:
            del self.sessions[session_token]
            return True, "Logout successful"
        
        return False, "Invalid session"
    
    def verify_session(self, session_token: str) -> Tuple[bool, Optional[str]]:
        """
        Verify session validity
        
        Returns:
            (valid, username)
        """
        if session_token not in self.sessions:
            return False, None
        
        session = self.sessions[session_token]
        
        # Check timeout
        if datetime.now() - session["created_at"] > self.session_timeout:
            del self.sessions[session_token]
            return False, None
        
        # Update activity
        session["last_activity"] = datetime.now()
        
        return True, session["username"]
    
    def get_user_profile(self, username: str) -> Optional[Dict]:
        """Get user profile"""
        if username not in self.users:
            return None
        
        user = self.users[username]
        return {
            "username": username,
            "email": user.get("email", ""),
            "created_at": user.get("created_at"),
            "profile": user.get("profile", {}),
            "stats": user.get("stats", {}),
            "preferences": user.get("preferences", {})
        }
    
    def update_user_profile(self, username: str, updates: Dict) -> Tuple[bool, str]:
        """Update user profile"""
        if username not in self.users:
            return False, "User not found"
        
        user = self.users[username]
        
        # Update profile fields
        if "name" in updates:
            user["profile"]["name"] = updates["name"]
        
        if "class" in updates:
            user["profile"]["class"] = updates["class"]
        
        if "subject_interests" in updates:
            user["profile"]["subject_interests"] = updates["subject_interests"]
        
        if "theme" in updates:
            user["preferences"]["theme"] = updates["theme"]
        
        if "difficulty_level" in updates:
            user["preferences"]["difficulty_level"] = updates["difficulty_level"]
        
        return True, "Profile updated successfully"
    
    def update_user_stats(self, username: str, **kwargs) -> bool:
        """Update user statistics"""
        if username not in self.users:
            return False
        
        user = self.users[username]
        stats = user["stats"]
        
        if "total_questions" in kwargs:
            stats["total_questions"] += kwargs["total_questions"]
        
        if "total_points" in kwargs:
            stats["total_points"] += kwargs["total_points"]
        
        if "current_streak" in kwargs:
            stats["current_streak"] = kwargs["current_streak"]
        
        if "longest_streak" in kwargs:
            stats["longest_streak"] = kwargs["longest_streak"]
        
        if "quizzes_taken" in kwargs:
            stats["quizzes_taken"] += kwargs["quizzes_taken"]
        
        if "quiz_score" in kwargs:
            # Update average score
            old_avg = stats["avg_quiz_score"]
            old_count = stats["quizzes_taken"]
            new_score = kwargs["quiz_score"]
            
            stats["avg_quiz_score"] = (old_avg * old_count + new_score) / (old_count + 1)
        
        return True
    
    def change_password(self, username: str, old_password: str, new_password: str) -> Tuple[bool, str]:
        """Change user password"""
        if username not in self.users:
            return False, "User not found"
        
        user = self.users[username]
        
        if not self._verify_password(old_password, user["password_hash"]):
            return False, "Old password is incorrect"
        
        if len(new_password) < 6:
            return False, "New password must be at least 6 characters"
        
        user["password_hash"] = self._hash_password(new_password)
        return True, "Password changed successfully"
    
    def get_leaderboard(self, limit: int = 20) -> list:
        """Get leaderboard sorted by points"""
        users_list = []
        
        for username, user in self.users.items():
            users_list.append({
                "username": username,
                "points": user["stats"]["total_points"],
                "streak": user["stats"]["current_streak"],
                "questions": user["stats"]["total_questions"],
                "quizzes": user["stats"]["quizzes_taken"],
                "avg_score": user["stats"]["avg_quiz_score"]
            })
        
        # Sort by points
        users_list.sort(key=lambda x: x["points"], reverse=True)
        
        # Add rank
        for rank, user in enumerate(users_list[:limit], 1):
            user["rank"] = rank
        
        return users_list[:limit]
    
    def _hash_password(self, password: str) -> str:
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def _verify_password(self, password: str, password_hash: str) -> bool:
        """Verify password against hash"""
        return self._hash_password(password) == password_hash


# Global instance
user_manager = UserManager()
