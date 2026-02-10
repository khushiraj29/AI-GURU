"""
AI GURU - Dynamic Quiz Generator
Generates quizzes based on selected topics from NCERT database
"""

import random
from typing import List, Dict, Optional
from .ncert_database import NCERT_DATABASE

class DynamicQuizGenerator:
    """Generate quizzes dynamically based on topics"""
    
    def __init__(self):
        self.ncert_db = NCERT_DATABASE
        self.generated_quizzes = {}  # Store generated quizzes
        self.user_quiz_history = {}  # Track user quiz attempts
    
    def get_available_topics(self, subject: str, standard: str) -> Dict:
        """
        Get all available topics for a subject
        
        Args:
            subject: physics, chemistry, mathematics, biology
            standard: 11 or 12
            
        Returns:
            Dictionary with chapters and topics
        """
        key = f"{subject}_{standard}"
        if key not in self.ncert_db:
            return {}
        
        chapters = self.ncert_db[key]
        topics_list = {}
        
        for ch_id, chapter in chapters.items():
            topics_list[ch_id] = {
                "chapter_name": chapter["name"],
                "topics": chapter["topics"],
                "key_concepts": chapter.get("key_concepts", [])
            }
        
        return topics_list
    
    def generate_quiz_from_topic(self, subject: str, standard: str, 
                                  chapter_id: str, num_questions: int = 5) -> List[Dict]:
        """
        Generate quiz questions from a specific topic
        
        Args:
            subject: Physics, Chemistry, Maths, Biology
            standard: 11 or 12
            chapter_id: Chapter ID from NCERT database
            num_questions: Number of questions to generate
            
        Returns:
            List of quiz questions
        """
        key = f"{subject}_{standard}"
        
        if key not in self.ncert_db:
            return []
        
        chapters = self.ncert_db[key]
        if chapter_id not in chapters:
            return []
        
        chapter = chapters[chapter_id]
        topics = chapter["topics"]
        key_concepts = chapter.get("key_concepts", [])
        
        # Generate questions based on topics and key concepts
        questions = self._create_questions(
            subject=subject,
            standard=standard,
            chapter_name=chapter["name"],
            topics=topics,
            key_concepts=key_concepts,
            num_questions=num_questions
        )
        
        return questions
    
    def _create_questions(self, subject: str, standard: str, chapter_name: str,
                         topics: List[str], key_concepts: List[str],
                         num_questions: int) -> List[Dict]:
        """
        Create quiz questions from topics
        """
        questions = []
        question_types = ["conceptual", "numerical", "application"]
        
        for i in range(num_questions):
            # Select random topic and concept
            topic = random.choice(topics)
            concept = random.choice(key_concepts) if key_concepts else topic
            qtype = random.choice(question_types)
            
            question = self._generate_question(
                subject=subject,
                standard=standard,
                chapter_name=chapter_name,
                topic=topic,
                concept=concept,
                question_type=qtype,
                question_id=f"{subject}_{standard}_{chapter_name.replace(' ', '_')}_{i}"
            )
            
            questions.append(question)
        
        return questions
    
    def _generate_question(self, subject: str, standard: str, chapter_name: str,
                          topic: str, concept: str, question_type: str,
                          question_id: str) -> Dict:
        """
        Generate a single question
        """
        # Question templates based on subject and type
        templates = {
            "physics": {
                "conceptual": [
                    f"What is the definition of {concept}?",
                    f"Explain the concept of {concept} in {topic}",
                    f"What is the relationship between {topic} and {concept}?",
                    f"How does {concept} apply to {topic}?",
                    f"Derive the formula for {concept} in {topic}"
                ],
                "numerical": [
                    f"Calculate the value of {concept} in the given {topic} problem",
                    f"Solve the numerical based on {concept} in {topic}",
                    f"A problem involving {topic}: Find {concept}",
                    f"In {topic}, if {concept} is X, find Y"
                ],
                "application": [
                    f"How is {concept} applied in real-world {topic}?",
                    f"Describe practical applications of {topic}",
                    f"Give an example where {concept} is used in {topic}"
                ]
            },
            "chemistry": {
                "conceptual": [
                    f"Define {concept} in the context of {topic}",
                    f"Explain the mechanism of {topic} related to {concept}",
                    f"What are the properties of {concept}?",
                    f"How is {concept} formed in {topic}?",
                    f"Compare and contrast {topic} with {concept}"
                ],
                "numerical": [
                    f"Calculate the moles in {topic} reaction involving {concept}",
                    f"Solve for concentration in {topic} using {concept}",
                    f"Determine the mass percentage in {topic}",
                    f"Calculate the oxidation state in {topic}"
                ],
                "application": [
                    f"Industrial application of {topic} and {concept}",
                    f"How is {concept} used in {topic} in daily life?",
                    f"Explain the use of {concept} in {topic}"
                ]
            },
            "mathematics": {
                "conceptual": [
                    f"Prove the theorem related to {concept} in {topic}",
                    f"Derive the formula for {concept}",
                    f"Explain the concept of {concept} in {topic}",
                    f"What is the geometric interpretation of {concept}?",
                    f"Describe the properties of {concept} in {topic}"
                ],
                "numerical": [
                    f"Solve the problem involving {concept} in {topic}",
                    f"Calculate the value of {concept}",
                    f"Find the solution to {topic} problem using {concept}",
                    f"If {concept} is given, find the required value in {topic}"
                ],
                "application": [
                    f"Apply {concept} to solve real-world {topic} problem",
                    f"How is {topic} used in practical applications?",
                    f"Give an example of {concept} in {topic}"
                ]
            },
            "biology": {
                "conceptual": [
                    f"Define {concept} in {topic}",
                    f"Explain the process of {topic} involving {concept}",
                    f"Describe the role of {concept} in {topic}",
                    f"What are the types of {concept} in {topic}?",
                    f"How does {concept} function in {topic}?"
                ],
                "numerical": [
                    f"Calculate the percentage of {concept} in {topic}",
                    f"Solve the numerical based on {topic}",
                    f"If {concept} increases, what happens to {topic}?",
                    f"Determine the ratio in {topic}"
                ],
                "application": [
                    f"Explain the application of {topic} in {concept}",
                    f"How does {concept} affect {topic}?",
                    f"Give medical applications of {concept} related to {topic}"
                ]
            }
        }
        
        # Get template
        subject_lower = subject.lower()
        if subject_lower not in templates:
            subject_lower = "physics"
        
        template_list = templates[subject_lower].get(question_type, templates[subject_lower]["conceptual"])
        question_text = random.choice(template_list)
        
        # Generate options
        difficulty = random.choice(["easy", "medium", "hard"])
        options = self._generate_options(concept, topic, subject, difficulty)
        
        # Correct answer (first option is correct)
        correct_answer = 0
        random.shuffle(options)
        correct_answer = options.index(options[0])
        
        return {
            "id": question_id,
            "chapter": chapter_name,
            "topic": topic,
            "question": question_text,
            "options": options,
            "correct_answer": correct_answer,
            "difficulty": difficulty,
            "points": {"easy": 5, "medium": 10, "hard": 15}[difficulty],
            "explanation": f"This question tests understanding of {concept} in {topic}",
            "subject": subject,
            "standard": standard,
            "type": question_type
        }
    
    def _generate_options(self, correct_answer: str, topic: str, 
                         subject: str, difficulty: str) -> List[str]:
        """
        Generate multiple choice options
        """
        option_patterns = {
            "physics": {
                "easy": [
                    f"Correct: {correct_answer} is the fundamental concept",
                    f"Incorrect: {topic} is unrelated",
                    f"Incorrect: This contradicts {correct_answer}",
                    f"Incorrect: {correct_answer} does not apply here"
                ],
                "medium": [
                    f"{correct_answer} - accurately describes",
                    f"Partial truth about {correct_answer}, but incomplete",
                    f"Confused with related but different concept",
                    f"Inverse or opposite of {correct_answer}"
                ],
                "hard": [
                    f"{correct_answer} under specific conditions",
                    f"True in similar scenario but not here",
                    f"Confuses {correct_answer} with similar term",
                    f"Correct for different topic, not {topic}"
                ]
            },
            "chemistry": {
                "easy": [
                    f"{correct_answer} - definitive answer",
                    f"Not related to {topic}",
                    f"True for different reaction",
                    f"Opposite of {correct_answer}"
                ],
                "medium": [
                    f"{correct_answer} is the correct concept",
                    f"Similar but different compound",
                    f"Partial oxidation state",
                    f"Wrong stoichiometric ratio"
                ],
                "hard": [
                    f"{correct_answer} under standard conditions",
                    f"True under different pH",
                    f"Confuses structural and functional isomer",
                    f"Correct for analogous compound"
                ]
            },
            "mathematics": {
                "easy": [
                    f"Answer: {correct_answer}",
                    f"Common calculation error: off by factor",
                    f"Wrong operation used",
                    f"Calculation mistake in simplification"
                ],
                "medium": [
                    f"{correct_answer} is the solution",
                    f"Correct method but arithmetic error",
                    f"Forgot to include constant",
                    f"Sign error in calculation"
                ],
                "hard": [
                    f"{correct_answer} satisfies all conditions",
                    f"Satisfies equation but violates domain",
                    f"Extraneous solution from algebraic manipulation",
                    f"Off-by-one error in combinatorics"
                ]
            },
            "biology": {
                "easy": [
                    f"{correct_answer} - accurate biological fact",
                    f"Unrelated to topic",
                    f"True for different organism",
                    f"Opposite process"
                ],
                "medium": [
                    f"{correct_answer} in humans",
                    f"True for prokaryotes, not eukaryotes",
                    f"Different stage of process",
                    f"Similar structure, different function"
                ],
                "hard": [
                    f"{correct_answer} in optimal conditions",
                    f"True under stress conditions",
                    f"Confuses similar life processes",
                    f"True for similar but different organisms"
                ]
            }
        }
        
        subject_lower = subject.lower()
        if subject_lower not in option_patterns:
            subject_lower = "physics"
        
        patterns = option_patterns[subject_lower][difficulty]
        return patterns
    
    def get_quiz_stats(self, user_id: str) -> Dict:
        """
        Get user's quiz statistics
        """
        if user_id not in self.user_quiz_history:
            return {
                "total_quizzes": 0,
                "total_correct": 0,
                "average_score": 0,
                "quizzes_by_subject": {},
                "topics_covered": []
            }
        
        history = self.user_quiz_history[user_id]
        
        return {
            "total_quizzes": len(history),
            "total_correct": sum(1 for q in history if q.get("correct")),
            "average_score": sum(q.get("score", 0) for q in history) / len(history) if history else 0,
            "quizzes_by_subject": self._stats_by_subject(history),
            "topics_covered": self._topics_covered(history)
        }
    
    def _stats_by_subject(self, history: List[Dict]) -> Dict:
        """Calculate stats by subject"""
        stats = {}
        for quiz in history:
            subject = quiz.get("subject", "unknown")
            if subject not in stats:
                stats[subject] = {"total": 0, "correct": 0}
            
            stats[subject]["total"] += 1
            if quiz.get("correct"):
                stats[subject]["correct"] += 1
        
        return stats
    
    def _topics_covered(self, history: List[Dict]) -> List[str]:
        """Get list of topics covered"""
        topics = set()
        for quiz in history:
            if "topic" in quiz:
                topics.add(quiz["topic"])
        return list(topics)


# Global instance
dynamic_quiz_generator = DynamicQuizGenerator()
