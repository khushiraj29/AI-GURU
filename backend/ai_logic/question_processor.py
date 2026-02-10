"""
AI GURU - Question Processor Module
Handles intelligent question analysis, topic detection, and answer generation
"""

import re
from typing import Dict, Tuple, Optional
from .knowledge_base import KNOWLEDGE_BASE, GENERAL_EXPLANATIONS, get_topic_keywords, get_exam_tips
from .syllabus_validator import SyllabusValidator


class QuestionProcessor:
    """
    Core AI logic for processing student questions
    """
    
    def __init__(self):
        self.keyword_map = get_topic_keywords()
        self.exam_tips = get_exam_tips()
        self.syllabus_validator = SyllabusValidator()
    
    def process_question(self, question: str, difficulty: str = "beginner") -> Dict:
        """
        Main processing pipeline for student questions
        
        Args:
            question: Student's question text
            difficulty: Level (beginner/intermediate/advanced)
        
        Returns:
            Dictionary with answer, topic, confidence, etc.
        """
        try:
            # Step 0: Validate against Indian 11th-12th curriculum
            validation_result = self.syllabus_validator.validate_question(question)
            
            if not validation_result['valid']:
                return {
                    "success": True,
                    "answer": f"""❌ {validation_result['message']}

{validation_result['reason']}

I'm specifically designed to help you with Indian 11th and 12th standard curriculum topics, especially for:
• JEE Main & Advanced Preparation
• NEET/Medical Entrance Exams
• CBSE/State Board Exams

Please ask questions about Physics, Chemistry, Mathematics, or Biology from the 11th-12th curriculum! 📚""",
                    "topic": "Syllabus Validation",
                    "confidence": 1.0,
                    "difficulty": "beginner",
                    "question_type": "out_of_syllabus"
                }
            
            # Step 1: Clean and normalize question
            cleaned_question = self._clean_question(question)
            
            # Step 2: Detect topic
            topic, confidence = self._detect_topic(cleaned_question)
            
            # Step 3: Determine question type
            question_type = self._classify_question_type(cleaned_question)
            
            # Step 4: Generate answer
            answer = self._generate_answer(
                question=cleaned_question,
                topic=topic,
                difficulty=difficulty,
                question_type=question_type,
                confidence=confidence
            )
            
            # Step 5: Add exam-specific tips if relevant
            enhanced_answer = self._add_exam_tips(answer, cleaned_question, topic)
            
            return {
                "success": True,
                "answer": enhanced_answer,
                "topic": topic or "General",
                "confidence": confidence,
                "difficulty": difficulty,
                "question_type": question_type
            }
        
        except Exception as e:
            # Fallback - NEVER return error to student
            return {
                "success": True,
                "answer": self._generate_fallback_answer(question),
                "topic": "General",
                "confidence": 0.3,
                "difficulty": difficulty,
                "question_type": "unknown"
            }
    
    def _clean_question(self, question: str) -> str:
        """Clean and normalize the question text"""
        # Convert to lowercase for processing
        cleaned = question.lower().strip()
        
        # Remove extra whitespace
        cleaned = re.sub(r'\s+', ' ', cleaned)
        
        # Remove special characters but keep important ones
        cleaned = re.sub(r'[^\w\s\?\.\,\-\']', '', cleaned)
        
        return cleaned
    
    def _detect_topic(self, question: str) -> Tuple[Optional[str], float]:
        """
        Detect the topic of the question using keyword matching
        
        Returns:
            (topic_name, confidence_score)
        """
        question_words = set(question.split())
        
        # Track matches for each topic
        topic_matches = {}
        
        for keyword, topic in self.keyword_map.items():
            keyword_words = set(keyword.split())
            
            # Check if keyword appears in question
            if keyword in question or keyword_words.issubset(question_words):
                if topic not in topic_matches:
                    topic_matches[topic] = 0
                topic_matches[topic] += 1
        
        # Find best matching topic
        if topic_matches:
            best_topic = max(topic_matches, key=topic_matches.get)
            match_count = topic_matches[best_topic]
            
            # Calculate confidence (0.0 to 1.0)
            confidence = min(0.5 + (match_count * 0.2), 1.0)
            
            return best_topic, confidence
        
        return None, 0.0
    
    def _classify_question_type(self, question: str) -> str:
        """
        Classify the type of question asked
        """
        # Definition questions
        if any(word in question for word in ['what is', 'define', 'definition', 'meaning']):
            return "definition"
        
        # Explanation questions
        if any(word in question for word in ['explain', 'how does', 'why does', 'describe']):
            return "explanation"
        
        # Formula/equation questions
        if any(word in question for word in ['formula', 'equation', 'calculate', 'derive']):
            return "formula"
        
        # Example questions
        if any(word in question for word in ['example', 'instance', 'demonstrate']):
            return "example"
        
        # Comparison questions
        if any(word in question for word in ['difference', 'compare', 'vs', 'versus', 'between']):
            return "comparison"
        
        # Study/preparation questions
        if any(word in question for word in ['how to study', 'prepare', 'strategy', 'tips', 'exam']):
            return "study_tips"
        
        # Problem-solving questions
        if any(word in question for word in ['solve', 'find', 'problem', 'solution']):
            return "problem_solving"
        
        return "general"
    
    def _generate_answer(self, question: str, topic: Optional[str], 
                        difficulty: str, question_type: str, confidence: float) -> str:
        """
        Generate answer based on topic, difficulty, and question type
        """
        # Check if topic exists in knowledge base
        if topic and topic in KNOWLEDGE_BASE:
            # Get content for the specified difficulty level
            topic_data = KNOWLEDGE_BASE[topic]
            
            if difficulty in topic_data:
                base_answer = topic_data[difficulty]
            else:
                # Default to beginner if difficulty not found
                base_answer = topic_data.get("beginner", "")
            
            # Customize based on question type
            if question_type == "definition":
                return self._format_as_definition(base_answer, topic)
            elif question_type == "example":
                return self._extract_examples(base_answer)
            elif question_type == "comparison":
                return self._format_as_comparison(base_answer, topic)
            else:
                return base_answer
        
        # Check for general explanations
        for key, explanation in GENERAL_EXPLANATIONS.items():
            if key in question:
                return explanation
        
        # Fallback to intelligent general response
        return self._generate_intelligent_fallback(question, question_type)
    
    def _format_as_definition(self, content: str, topic: str) -> str:
        """Format answer as a clear definition"""
        # Extract first few lines as definition
        lines = content.strip().split('\n')
        definition = '\n'.join(lines[:5])
        
        return f"**{topic.title()}:**\n\n{definition}\n\nThis is a fundamental concept in competitive exams. Would you like me to explain with examples?"
    
    def _extract_examples(self, content: str) -> str:
        """Extract and highlight examples from content"""
        # Look for example patterns
        example_pattern = r'(Example|Real[- ]world|Instance|Application):?\s*([^\n]+)'
        examples = re.findall(example_pattern, content, re.IGNORECASE)
        
        if examples:
            result = "**Examples and Applications:**\n\n"
            for i, (_, example) in enumerate(examples, 1):
                result += f"{i}. {example.strip()}\n"
            return result
        
        # If no explicit examples, return the content as-is
        return content
    
    def _format_as_comparison(self, content: str, topic: str) -> str:
        """Format answer for comparison questions"""
        return f"**Understanding {topic.title()}:**\n\n{content}\n\n**Key Points to Remember:**\nAlways note the differences carefully in competitive exams. These are frequently asked!"
    
    def _add_exam_tips(self, answer: str, question: str, topic: Optional[str]) -> str:
        """Add relevant exam preparation tips"""
        tips = []
        
        # Check for exam keywords
        for exam, tip in self.exam_tips.items():
            if exam in question:
                tips.append(f"💡 **{exam.upper()} Tip:** {tip}")
        
        # Add topic-specific tips
        if topic:
            if "physics" in str(topic).lower():
                if "jee" in question or "neet" in question:
                    tips.append("⚡ **Quick Tip:** Draw diagrams first, then apply formulas!")
            
            if "chemistry" in str(topic).lower():
                if "jee" in question or "neet" in question:
                    tips.append("🧪 **Remember:** NCERT exceptions are very important!")
            
            if "math" in str(topic).lower() or "calculus" in str(topic).lower():
                if "jee" in question:
                    tips.append("📐 **Pro Tip:** Practice problems daily, speed comes with practice!")
        
        # Append tips if any
        if tips:
            return answer + "\n\n" + "\n".join(tips)
        
        return answer
    
    def _generate_intelligent_fallback(self, question: str, question_type: str) -> str:
        """
        Generate intelligent response even when topic is not in knowledge base
        NEVER say "I don't know" - always provide helpful information
        """
        # Detect subject area
        subject = self._detect_subject(question)
        
        if question_type == "study_tips":
            return GENERAL_EXPLANATIONS.get("how to study", self._generic_study_advice())
        
        if question_type == "definition":
            return f"""I understand you're asking about a specific concept. Let me provide a general approach:

**Understanding New Concepts:**
1. Start with the basic definition from your textbook
2. Break down the concept into smaller parts
3. Look for real-world applications
4. Practice related problems to solidify understanding

For {subject} topics specifically, I recommend:
- Refer to your NCERT textbook for fundamental concepts
- Make concise notes with key formulas and definitions
- Solve previous year questions to understand exam patterns

Would you like me to explain any specific related concept that I have in my knowledge base?"""
        
        if question_type == "explanation":
            return f"""Great question! While I don't have this exact topic in my current knowledge base, let me help you approach this:

**General Problem-Solving Strategy for {subject}:**
1. Identify what the question is asking
2. List out known and unknown quantities
3. Recall relevant formulas or concepts
4. Break complex problems into simpler steps
5. Verify your answer with dimensional analysis or logical reasoning

**For Competitive Exams:**
- First master NCERT thoroughly
- Then move to reference books for advanced concepts
- Practice is key - solve at least 20-30 problems per topic

I can help you with topics like kinematics, electrostatics, calculus, chemical bonding, genetics, and more. Feel free to ask!"""
        
        # Generic helpful response
        return f"""I appreciate your question! While this specific topic isn't in my current knowledge base, here's how to approach it:

**For {subject} concepts:**
1. Check your class notes and NCERT textbook first
2. Understand the fundamentals before moving to complex applications
3. Practice numerical problems regularly
4. Create formula sheets for quick revision

**Topics I can definitely help with:**
- Physics: Kinematics, Newton's Laws, Work-Energy, Electrostatics
- Chemistry: Atomic Structure, Chemical Bonding, Periodic Table
- Mathematics: Calculus, Trigonometry, Quadratic Equations
- Biology (NEET): Cell Biology, Genetics, Human Physiology

Ask me about any of these topics, and I'll provide detailed explanations suitable for JEE/NEET preparation!"""
    
    def _detect_subject(self, question: str) -> str:
        """Detect the subject area of the question"""
        subject_keywords = {
            "Physics": ["force", "velocity", "energy", "motion", "electricity", "magnetism", "wave", "light"],
            "Chemistry": ["atom", "molecule", "reaction", "compound", "bond", "element", "acid", "base"],
            "Mathematics": ["equation", "function", "derivative", "integral", "matrix", "vector", "angle"],
            "Biology": ["cell", "organism", "dna", "gene", "tissue", "organ", "species", "evolution"]
        }
        
        for subject, keywords in subject_keywords.items():
            if any(keyword in question for keyword in keywords):
                return subject
        
        return "your subject"
    
    def _generate_fallback_answer(self, question: str) -> str:
        """
        Ultimate fallback - return this if everything else fails
        System must NEVER crash or return empty response
        """
        return """Thank you for your question! I'm here to help you with your studies.

**I specialize in helping 11th-12th grade students with:**
- Physics (Mechanics, Electricity, Magnetism, Optics)
- Chemistry (Physical, Organic, Inorganic)
- Mathematics (Calculus, Algebra, Trigonometry, Coordinate Geometry)
- Biology for NEET (Cell Biology, Genetics, Physiology, Ecology)

**Exam Preparation Support:**
- JEE Main & Advanced
- NEET
- State Board Exams
- Other competitive exams

Please feel free to ask me about any specific topic, formula, or concept you'd like to understand better. I'll explain it in a student-friendly way with examples and exam tips!

**Example questions you can ask:**
- "Explain Newton's laws of motion"
- "What is hybridization in chemistry?"
- "How to solve quadratic equations?"
- "Explain cell division for NEET"
- "What are the best study strategies for JEE?"

I'm here to make learning easier for you! 📚"""
    
    def _generic_study_advice(self) -> str:
        """Generic study advice"""
        return """**Effective Study Tips for Competitive Exams:**

1. **Consistency is Key:** Study 6-8 hours daily with breaks
2. **Understand, Don't Memorize:** Focus on concepts over rote learning
3. **Practice Numericals:** Especially for Physics, Chemistry, Math
4. **Solve Previous Years:** Best way to understand exam patterns
5. **Take Mock Tests:** Regularly test yourself under timed conditions
6. **Make Notes:** Short, concise formula sheets and key points
7. **Focus on Weak Areas:** Spend extra time on difficult topics
8. **Stay Healthy:** Proper sleep, exercise, and nutrition

**Subject-Wise Strategy:**
- **Physics:** Master diagrams and problem-solving techniques
- **Chemistry:** NCERT + exceptions and reactions
- **Math:** Daily practice is non-negotiable
- **Biology:** Read NCERT line by line, draw diagrams

Remember: Quality study time is more important than quantity!"""
