"""
AI GURU - Syllabus Validator Module
Ensures questions are restricted to Indian 11th-12th Standard Curriculum (2025-26)
Subjects: Physics, Chemistry, Mathematics, Biology (NEET)
"""

# ==========================================
# Indian 11th-12th Syllabus Keywords
# ==========================================

ALLOWED_SUBJECTS = {
    'physics': {
        'class_11': [
            'kinematics', 'dynamics', 'newton laws', 'work energy power',
            'circular motion', 'gravitation', 'elasticity', 'oscillations',
            'waves', 'thermodynamics', 'kinetic theory'
        ],
        'class_12': [
            'electric charge', 'electrostatics', 'current electricity',
            'magnetism', 'electromagnetic induction', 'alternating current',
            'electromagnetic waves', 'optics', 'dual nature', 'atomic physics',
            'nuclear physics', 'semiconductor'
        ]
    },
    'chemistry': {
        'class_11': [
            'atomic structure', 'periodic table', 'chemical bonding',
            'states of matter', 'thermodynamics', 'equilibrium',
            'redox reactions', 'hydrogen', 'alkali metals', 'alkaline earth',
            'boron family', 'carbon family', 'nitrogen family', 'oxygen family',
            'halogens', 'noble gases', 'organic chemistry basics'
        ],
        'class_12': [
            'solution', 'electrochemistry', 'chemical kinetics', 'surface chemistry',
            'coordination compounds', 'alkanes', 'alkenes', 'alkynes',
            'aromatic compounds', 'alcohols', 'phenols', 'ethers', 'aldehydes',
            'ketones', 'carboxylic acids', 'amines', 'polymers', 'biomolecules'
        ]
    },
    'mathematics': {
        'class_11': [
            'sets', 'relations', 'functions', 'trigonometry', 'complex numbers',
            'linear inequalities', 'permutation combination', 'binomial theorem',
            'sequences series', 'limits', 'derivatives', 'integral calculus'
        ],
        'class_12': [
            'inverse trigonometry', 'matrices', 'determinants', 'linear equations',
            'continuity', 'differentiation', 'applications of derivatives',
            'indefinite integration', 'definite integration', 'differential equations',
            'vectors', 'three-dimensional geometry', 'probability'
        ]
    },
    'biology': {  # NEET focus
        'class_11': [
            'cell biology', 'cell division', 'photosynthesis', 'respiration',
            'plant physiology', 'human physiology', 'digestion', 'circulation',
            'respiration', 'excretion', 'nervous system', 'endocrine system'
        ],
        'class_12': [
            'reproduction', 'genetics', 'molecular biology', 'biotechnology',
            'ecology', 'environmental biology', 'evolution', 'human health',
            'immune system', 'microorganisms', 'plants growth', 'behavior'
        ]
    }
}

# Restricted topics (topics beyond 11th-12th or too advanced)
RESTRICTED_KEYWORDS = [
    'quantum mechanics', 'special relativity', 'general relativity',
    'string theory', 'particle physics', 'quantum field theory',
    'advanced topology', 'abstract algebra', 'functional analysis',
    'graduate level', 'research', 'phd', 'postdoc'
]

# JEE/NEET specific allowed topics
JEE_NEET_TOPICS = {
    'jee': [
        'jee main', 'jee advanced', 'competitive exam', 'iit',
        'engineering entrance', 'mock test', 'previous year'
    ],
    'neet': [
        'neet', 'medical entrance', 'aiims', 'medical college',
        'all india exam', 'neet preparation'
    ],
    'boards': [
        'cbse', 'icse', 'state board', 'board exam', 'class 11', 'class 12'
    ]
}

# Board exam specific topics
BOARD_EXAM_FOCUS = [
    'cbse', 'icse', 'maharashtra board', 'karnataka board',
    'tamil nadu board', 'telangana board', 'all india'
]


class SyllabusValidator:
    """Validates if questions are within Indian 11th-12th standard curriculum"""
    
    def __init__(self):
        self.allowed_subjects = ALLOWED_SUBJECTS
        self.restricted_keywords = RESTRICTED_KEYWORDS
        self.jee_neet_topics = JEE_NEET_TOPICS
        
    def is_valid_subject(self, question: str) -> bool:
        """
        Check if question belongs to allowed subjects
        
        Args:
            question: Student's question
            
        Returns:
            True if question is about allowed subject, False otherwise
        """
        question_lower = question.lower()
        
        # Check for restricted keywords
        for restricted in self.restricted_keywords:
            if restricted in question_lower:
                return False
        
        # Check for allowed subject keywords
        for subject, topics in self.allowed_subjects.items():
            all_topics = topics.get('class_11', []) + topics.get('class_12', [])
            for topic in all_topics:
                if topic in question_lower:
                    return True
        
        # Check for JEE/NEET/Board exam context
        for exam_type, keywords in self.jee_neet_topics.items():
            for keyword in keywords:
                if keyword in question_lower:
                    return True
        
        return False
    
    def get_subject_and_class(self, question: str) -> dict:
        """
        Determine subject and class level from question
        
        Args:
            question: Student's question
            
        Returns:
            Dictionary with subject and class information
        """
        question_lower = question.lower()
        result = {
            'subject': None,
            'class': None,
            'topics': [],
            'is_jee_neet': False
        }
        
        # Check each subject
        for subject, topics in self.allowed_subjects.items():
            class_11_topics = topics.get('class_11', [])
            class_12_topics = topics.get('class_12', [])
            
            for topic in class_11_topics:
                if topic in question_lower:
                    result['subject'] = subject
                    result['class'] = '11'
                    result['topics'].append(topic)
            
            for topic in class_12_topics:
                if topic in question_lower:
                    result['subject'] = subject
                    result['class'] = '12'
                    result['topics'].append(topic)
        
        # Check for JEE/NEET
        for keyword in self.jee_neet_topics.get('jee', []):
            if keyword in question_lower:
                result['is_jee_neet'] = 'JEE'
        
        for keyword in self.jee_neet_topics.get('neet', []):
            if keyword in question_lower:
                result['is_jee_neet'] = 'NEET'
        
        return result
    
    def validate_question(self, question: str) -> dict:
        """
        Complete validation of question
        
        Args:
            question: Student's question
            
        Returns:
            Dictionary with validation result
        """
        if not question or len(question.strip()) == 0:
            return {
                'valid': False,
                'reason': 'empty_question',
                'message': 'Please ask a valid question!'
            }
        
        if len(question) > 500:
            return {
                'valid': False,
                'reason': 'too_long',
                'message': 'Question is too long. Keep it under 500 characters.'
            }
        
        if len(question) < 5:
            return {
                'valid': False,
                'reason': 'too_short',
                'message': 'Please provide more details in your question.'
            }
        
        # Check if question is within syllabus
        if not self.is_valid_subject(question):
            return {
                'valid': False,
                'reason': 'out_of_syllabus',
                'message': 'AI Guru can only answer questions related to Indian 11th-12th standard curriculum (Physics, Chemistry, Mathematics, Biology). Please ask questions about JEE/NEET or Board exam topics! 📚',
                'suggestion': 'Try asking about Physics, Chemistry, Maths, or Biology topics from 11th or 12th standard.'
            }
        
        # Get subject and class info
        subject_info = self.get_subject_and_class(question)
        
        return {
            'valid': True,
            'reason': 'valid_question',
            'message': 'Question is valid!',
            'subject': subject_info.get('subject'),
            'class': subject_info.get('class'),
            'topics': subject_info.get('topics'),
            'is_jee_neet': subject_info.get('is_jee_neet')
        }


# Global instance
validator = SyllabusValidator()


def is_within_syllabus(question: str) -> bool:
    """Quick check if question is within syllabus"""
    return validator.is_valid_subject(question)


def validate_and_get_info(question: str) -> dict:
    """Validate question and get subject info"""
    return validator.validate_question(question)
