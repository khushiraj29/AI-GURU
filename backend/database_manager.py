"""
AI GURU - Database Manager
Handles SQLite database operations for logging questions and responses
"""

import sqlite3
import os
from datetime import datetime
from typing import Optional, List, Dict


class DatabaseManager:
    """
    Manages database operations for AI GURU
    Logs all questions and responses for analytics
    """
    
    def __init__(self, db_path: str = "database/ai_guru.db"):
        self.db_path = db_path
        self._ensure_database_exists()
    
    def _ensure_database_exists(self):
        """Create database and tables if they don't exist"""
        # Ensure directory exists
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir, exist_ok=True)
        
        # Create tables
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Questions log table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS question_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                topic TEXT,
                difficulty TEXT,
                confidence REAL,
                question_type TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                response_time_ms INTEGER
            )
        ''')
        
        # Statistics table (for analytics)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS statistics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                stat_date DATE DEFAULT CURRENT_DATE,
                total_questions INTEGER DEFAULT 0,
                avg_confidence REAL DEFAULT 0.0,
                most_common_topic TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def log_question(self, question: str, answer: str, topic: str, 
                    difficulty: str, confidence: float, question_type: str,
                    response_time_ms: int = 0) -> bool:
        """
        Log a question-answer pair to the database
        
        Args:
            question: The student's question
            answer: The generated answer
            topic: Detected topic
            difficulty: Difficulty level
            confidence: Confidence score (0.0 to 1.0)
            question_type: Type of question
            response_time_ms: Response time in milliseconds
        
        Returns:
            bool: True if logged successfully
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO question_log 
                (question, answer, topic, difficulty, confidence, question_type, response_time_ms)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (question, answer, topic, difficulty, confidence, question_type, response_time_ms))
            
            conn.commit()
            conn.close()
            return True
        
        except Exception as e:
            print(f"Database logging error: {e}")
            return False
    
    def get_recent_questions(self, limit: int = 10) -> List[Dict]:
        """
        Retrieve recent questions from the database
        
        Args:
            limit: Number of recent questions to retrieve
        
        Returns:
            List of question dictionaries
        """
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row  # Return rows as dictionaries
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, question, topic, difficulty, confidence, timestamp
                FROM question_log
                ORDER BY timestamp DESC
                LIMIT ?
            ''', (limit,))
            
            rows = cursor.fetchall()
            conn.close()
            
            return [dict(row) for row in rows]
        
        except Exception as e:
            print(f"Database retrieval error: {e}")
            return []
    
    def get_statistics(self) -> Dict:
        """
        Get usage statistics from the database
        
        Returns:
            Dictionary with statistics
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Total questions
            cursor.execute('SELECT COUNT(*) FROM question_log')
            total_questions = cursor.fetchone()[0]
            
            # Average confidence
            cursor.execute('SELECT AVG(confidence) FROM question_log')
            avg_confidence = cursor.fetchone()[0] or 0.0
            
            # Most common topic
            cursor.execute('''
                SELECT topic, COUNT(*) as count 
                FROM question_log 
                GROUP BY topic 
                ORDER BY count DESC 
                LIMIT 1
            ''')
            result = cursor.fetchone()
            most_common_topic = result[0] if result else "N/A"
            
            # Questions by difficulty
            cursor.execute('''
                SELECT difficulty, COUNT(*) as count 
                FROM question_log 
                GROUP BY difficulty
            ''')
            difficulty_dist = {row[0]: row[1] for row in cursor.fetchall()}
            
            conn.close()
            
            return {
                "total_questions": total_questions,
                "average_confidence": round(avg_confidence, 2),
                "most_common_topic": most_common_topic,
                "difficulty_distribution": difficulty_dist
            }
        
        except Exception as e:
            print(f"Statistics error: {e}")
            return {
                "total_questions": 0,
                "average_confidence": 0.0,
                "most_common_topic": "N/A",
                "difficulty_distribution": {}
            }
    
    def get_topic_frequency(self) -> List[Dict]:
        """
        Get frequency of topics asked
        
        Returns:
            List of {topic, count} dictionaries
        """
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT topic, COUNT(*) as count 
                FROM question_log 
                GROUP BY topic 
                ORDER BY count DESC 
                LIMIT 10
            ''')
            
            rows = cursor.fetchall()
            conn.close()
            
            return [dict(row) for row in rows]
        
        except Exception as e:
            print(f"Topic frequency error: {e}")
            return []
