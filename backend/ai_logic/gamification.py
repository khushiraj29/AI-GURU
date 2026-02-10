"""
AI GURU - Gamification Module
Daily streaks, quizzes, and leaderboard system
"""

import json
import sqlite3
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from pathlib import Path

# ==========================================
# Quiz Questions Database
# ==========================================

DAILY_QUIZZES = {
    'physics_class_11': [
        {
            'id': 'p11_01',
            'question': 'A particle moves with constant acceleration. If its velocity increases from 10 m/s to 20 m/s in 5 seconds, what is the acceleration?',
            'options': ['1 m/s²', '2 m/s²', '3 m/s²', '4 m/s²'],
            'correct': 1,
            'points': 10,
            'difficulty': 'easy',
            'explanation': 'Using v = u + at: 20 = 10 + a(5), so a = 2 m/s²'
        },
        {
            'id': 'p11_02',
            'question': 'What is the SI unit of force?',
            'options': ['Dyne', 'Newton', 'Pascal', 'Watt'],
            'correct': 1,
            'points': 5,
            'difficulty': 'easy',
            'explanation': 'Newton (N) is the SI unit of force. 1 N = 1 kg·m/s²'
        },
        {
            'id': 'p11_03',
            'question': 'A body is in equilibrium. What can we conclude?',
            'options': ['Velocity is zero', 'Acceleration is zero', 'Net force is zero', 'All of the above'],
            'correct': 2,
            'points': 10,
            'difficulty': 'medium',
            'explanation': 'In equilibrium, net force = 0 (by Newton\'s first law). Velocity can be zero or constant.'
        }
    ],
    'chemistry_class_11': [
        {
            'id': 'c11_01',
            'question': 'What is the atomic number of oxygen?',
            'options': ['6', '7', '8', '9'],
            'correct': 2,
            'points': 5,
            'difficulty': 'easy',
            'explanation': 'Oxygen has atomic number 8 (8 protons in nucleus)'
        },
        {
            'id': 'c11_02',
            'question': 'Which bond is formed between H and Cl in HCl?',
            'options': ['Ionic', 'Covalent', 'Coordinate', 'Metallic'],
            'correct': 1,
            'points': 10,
            'difficulty': 'medium',
            'explanation': 'HCl has a covalent bond formed by sharing electrons between H and Cl atoms.'
        }
    ],
    'mathematics_class_11': [
        {
            'id': 'm11_01',
            'question': 'What is sin(0°)?',
            'options': ['0', '1', '-1', '½'],
            'correct': 0,
            'points': 5,
            'difficulty': 'easy',
            'explanation': 'sin(0°) = 0 (by definition of sine function)'
        },
        {
            'id': 'm11_02',
            'question': 'Find the derivative of x² with respect to x:',
            'options': ['x', '2x', 'x²', '2x²'],
            'correct': 1,
            'points': 10,
            'difficulty': 'medium',
            'explanation': 'd(x²)/dx = 2x (by power rule: d(xⁿ)/dx = n·xⁿ⁻¹)'
        }
    ],
    'biology_class_11': [
        {
            'id': 'b11_01',
            'question': 'What is the basic unit of life?',
            'options': ['Tissue', 'Organ', 'Cell', 'Organism'],
            'correct': 2,
            'points': 5,
            'difficulty': 'easy',
            'explanation': 'The cell is the basic structural and functional unit of life.'
        },
        {
            'id': 'b11_02',
            'question': 'Which process produces ATP in mitochondria?',
            'options': ['Photosynthesis', 'Respiration', 'Fermentation', 'Digestion'],
            'correct': 1,
            'points': 10,
            'difficulty': 'medium',
            'explanation': 'Aerobic respiration in mitochondria produces ATP (energy currency of cells)'
        }
    ]
}

ACHIEVEMENTS = {
    'first_question': {
        'name': 'First Step',
        'description': 'Asked your first question',
        'icon': '🚀'
    },
    'streak_7': {
        'name': 'Week Warrior',
        'description': '7 day learning streak',
        'icon': '🔥'
    },
    'streak_30': {
        'name': 'Month Master',
        'description': '30 day learning streak',
        'icon': '🏆'
    },
    'quiz_master': {
        'name': 'Quiz Master',
        'description': 'Scored 100% on a quiz',
        'icon': '💯'
    },
    'points_100': {
        'name': 'Century',
        'description': 'Earned 100 points',
        'icon': '⭐'
    },
    'points_1000': {
        'name': 'Millionaire',
        'description': 'Earned 1000 points',
        'icon': '💎'
    },
    'leaderboard_top_10': {
        'name': 'Top 10',
        'description': 'Ranked in top 10 of leaderboard',
        'icon': '🥇'
    }
}


class UserProfile:
    """User profile management"""
    
    def __init__(self, user_id: str, name: str):
        self.user_id = user_id
        self.name = name
        self.created_at = datetime.now().isoformat()
        self.last_active = datetime.now().isoformat()
        self.total_questions = 0
        self.total_points = 0
        self.current_streak = 0
        self.longest_streak = 0
        self.last_active_date = None
        self.achievements = []
        self.quiz_scores = []
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'user_id': self.user_id,
            'name': self.name,
            'created_at': self.created_at,
            'last_active': self.last_active,
            'total_questions': self.total_questions,
            'total_points': self.total_points,
            'current_streak': self.current_streak,
            'longest_streak': self.longest_streak,
            'achievements': self.achievements,
            'average_quiz_score': sum(self.quiz_scores) / len(self.quiz_scores) if self.quiz_scores else 0
        }


class StreakManager:
    """Manage learning streaks"""
    
    def __init__(self):
        self.streaks = {}  # user_id -> {date, streak_count}
    
    def update_streak(self, user_id: str) -> dict:
        """
        Update user's learning streak
        
        Returns:
            Dictionary with streak info
        """
        today = datetime.now().date().isoformat()
        
        if user_id not in self.streaks:
            self.streaks[user_id] = {
                'last_date': today,
                'current_streak': 1,
                'longest_streak': 1
            }
        else:
            user_streak = self.streaks[user_id]
            last_date = datetime.fromisoformat(user_streak['last_date']).date()
            today_date = datetime.now().date()
            
            days_diff = (today_date - last_date).days
            
            if days_diff == 0:
                # Same day, no streak change
                pass
            elif days_diff == 1:
                # Consecutive day, increase streak
                user_streak['current_streak'] += 1
                if user_streak['current_streak'] > user_streak['longest_streak']:
                    user_streak['longest_streak'] = user_streak['current_streak']
                user_streak['last_date'] = today
            else:
                # Streak broken, reset
                user_streak['current_streak'] = 1
                user_streak['last_date'] = today
        
        return self.streaks[user_id]
    
    def get_streak(self, user_id: str) -> dict:
        """Get user's current streak"""
        if user_id in self.streaks:
            return self.streaks[user_id]
        return {'current_streak': 0, 'longest_streak': 0}


class QuizManager:
    """Manage daily quizzes"""
    
    def __init__(self):
        self.daily_quizzes = DAILY_QUIZZES
        self.user_scores = {}  # user_id -> [scores]
    
    def get_daily_quiz(self, subject: str) -> Optional[dict]:
        """
        Get today's quiz for a subject
        
        Args:
            subject: Subject name (physics_class_11, etc.)
            
        Returns:
            Quiz question or None
        """
        if subject not in self.daily_quizzes:
            return None
        
        quizzes = self.daily_quizzes[subject]
        if not quizzes:
            return None
        
        # Return random quiz (in production, use date-based selection)
        import random
        quiz = random.choice(quizzes)
        
        # Don't return correct answer to frontend
        quiz_copy = quiz.copy()
        quiz_copy.pop('correct')
        return quiz_copy
    
    def submit_answer(self, quiz_id: str, answer_index: int) -> dict:
        """
        Submit quiz answer and get score
        
        Returns:
            Dictionary with result and points earned
        """
        # Find quiz
        quiz = None
        for quizzes in self.daily_quizzes.values():
            for q in quizzes:
                if q['id'] == quiz_id:
                    quiz = q
                    break
        
        if not quiz:
            return {'correct': False, 'points': 0, 'message': 'Quiz not found'}
        
        is_correct = answer_index == quiz['correct']
        points = quiz['points'] if is_correct else 0
        
        return {
            'correct': is_correct,
            'points': points,
            'correct_answer': quiz['options'][quiz['correct']],
            'explanation': quiz['explanation'],
            'message': '✅ Correct!' if is_correct else '❌ Incorrect!'
        }
    
    def get_quiz_stats(self, user_id: str) -> dict:
        """Get user's quiz statistics"""
        if user_id not in self.user_scores:
            return {'total_quizzes': 0, 'average_score': 0, 'total_points': 0}
        
        scores = self.user_scores[user_id]
        return {
            'total_quizzes': len(scores),
            'average_score': sum(scores) / len(scores) if scores else 0,
            'total_points': sum(scores)
        }


class Leaderboard:
    """Manage leaderboard"""
    
    def __init__(self):
        self.users = {}  # user_id -> profile
    
    def add_user(self, user_id: str, name: str) -> UserProfile:
        """Add user to leaderboard"""
        if user_id not in self.users:
            self.users[user_id] = UserProfile(user_id, name)
        return self.users[user_id]
    
    def update_user_stats(self, user_id: str, points_earned: int = 0, streak_count: int = 0, questions: int = 1):
        """Update user statistics"""
        if user_id in self.users:
            user = self.users[user_id]
            user.total_points += points_earned
            user.total_questions += questions
            if streak_count > 0:
                user.current_streak = streak_count
            user.last_active = datetime.now().isoformat()
    
    def get_user_stats(self, user_id: str) -> Optional[dict]:
        """Get user statistics"""
        if user_id in self.users:
            return self.users[user_id].to_dict()
        return None
    
    def get_leaderboard(self, limit: int = 20) -> List[dict]:
        """Get top users by points"""
        users_list = sorted(
            self.users.values(),
            key=lambda u: u.total_points,
            reverse=True
        )[:limit]
        
        leaderboard = []
        for rank, user in enumerate(users_list, 1):
            leaderboard.append({
                'rank': rank,
                'name': user.name,
                'points': user.total_points,
                'streak': user.current_streak,
                'questions': user.total_questions,
                'user_id': user.user_id
            })
        
        return leaderboard
    
    def get_streak_leaderboard(self, limit: int = 10) -> List[dict]:
        """Get top users by current streak"""
        users_list = sorted(
            self.users.values(),
            key=lambda u: u.current_streak,
            reverse=True
        )[:limit]
        
        leaderboard = []
        for rank, user in enumerate(users_list, 1):
            leaderboard.append({
                'rank': rank,
                'name': user.name,
                'streak': user.current_streak,
                'longest_streak': user.longest_streak,
                'points': user.total_points,
                'user_id': user.user_id
            })
        
        return leaderboard
    
    def get_user_rank(self, user_id: str) -> int:
        """Get user's rank by points"""
        users_list = sorted(
            self.users.values(),
            key=lambda u: u.total_points,
            reverse=True
        )
        
        for rank, user in enumerate(users_list, 1):
            if user.user_id == user_id:
                return rank
        
        return -1
    
    def get_user_achievements(self, user_id: str) -> List[dict]:
        """Get user's achievements"""
        if user_id not in self.users:
            return []
        
        user = self.users[user_id]
        achievements_list = []
        
        for achievement_id in user.achievements:
            if achievement_id in ACHIEVEMENTS:
                ach = ACHIEVEMENTS[achievement_id].copy()
                ach['id'] = achievement_id
                achievements_list.append(ach)
        
        return achievements_list
    
    def add_achievement(self, user_id: str, achievement_id: str):
        """Add achievement to user"""
        if user_id in self.users and achievement_id not in self.users[user_id].achievements:
            self.users[user_id].achievements.append(achievement_id)


# Global instances
streak_manager = StreakManager()
quiz_manager = QuizManager()
leaderboard = Leaderboard()
