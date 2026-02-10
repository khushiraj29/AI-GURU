/**
 * AI GURU Frontend - Configuration File
 * Contains application constants and settings
 */

// ==========================================
// API Configuration
// ==========================================

const API_CONFIG = {
  // Base URL for API requests
  BASE_URL: process.env.REACT_APP_API_URL || 'http://localhost:5000',

  // API Endpoints
  ENDPOINTS: {
    QUESTION: '/api/ask',
    ANALYTICS: '/api/analytics',
    HEALTH: '/api/health',
  },

  // Request timeout (milliseconds)
  REQUEST_TIMEOUT: 30000,

  // Max retries for failed requests
  MAX_RETRIES: 3,
};

// ==========================================
// Application Configuration
// ==========================================

const APP_CONFIG = {
  // Application name
  APP_NAME: 'AI GURU',

  // Application version
  VERSION: '1.0.0',

  // Environment
  ENVIRONMENT: process.env.NODE_ENV || 'development',

  // Debug mode
  DEBUG: true,

  // Feature flags
  FEATURES: {
    ANALYTICS: true,
    DARK_MODE: true,
    OFFLINE_MODE: false,
    PROGRESSIVE_WEB_APP: false,
  },
};

// ==========================================
// UI Configuration
// ==========================================

const UI_CONFIG = {
  // Question input
  QUESTION: {
    MIN_LENGTH: 5,
    MAX_LENGTH: 500,
    PLACEHOLDER: 'Ask your question here... (e.g., "What is Newton\'s second law?")',
  },

  // History
  HISTORY: {
    MAX_ITEMS: 10,
    STORAGE_KEY: 'aiGuru_history',
  },

  // Animations
  ANIMATION: {
    ENABLED: true,
    DURATION: 300, // milliseconds
  },

  // Notifications
  NOTIFICATION: {
    DURATION_SUCCESS: 3000,
    DURATION_ERROR: 5000,
    DURATION_INFO: 3000,
    DURATION_WARNING: 4000,
  },

  // Response metadata
  METADATA: {
    SHOW_RESPONSE_TIME: true,
    SHOW_CONFIDENCE: true,
    SHOW_TOPIC: true,
    SHOW_DIFFICULTY: true,
  },
};

// ==========================================
// Difficulty Levels
// ==========================================

const DIFFICULTY_LEVELS = {
  BEGINNER: {
    value: 'beginner',
    label: 'Beginner',
    description: 'Simple explanations with basic concepts',
  },
  INTERMEDIATE: {
    value: 'intermediate',
    label: 'Intermediate',
    description: 'Detailed explanations with formulas and examples',
  },
  ADVANCED: {
    value: 'advanced',
    label: 'Advanced',
    description: 'In-depth analysis with complex derivations',
  },
};

// ==========================================
// Subjects
// ==========================================

const SUBJECTS = {
  PHYSICS: 'Physics',
  CHEMISTRY: 'Chemistry',
  MATHEMATICS: 'Mathematics',
  BIOLOGY: 'Biology',
  GENERAL: 'General',
};

// ==========================================
// Messages & Strings
// ==========================================

const MESSAGES = {
  // Success messages
  SUCCESS: {
    ANSWER_RECEIVED: '✅ Answer ready!',
    HISTORY_SAVED: '✅ Question saved to history',
    COPIED: '✅ Copied to clipboard!',
  },

  // Error messages
  ERROR: {
    EMPTY_QUESTION: 'Please enter a question!',
    QUESTION_TOO_LONG: 'Question is too long. Maximum 500 characters.',
    QUESTION_TOO_SHORT: 'Question must be at least 5 characters.',
    CONNECTION_ERROR: '❌ Connection error. Please check your internet connection.',
    SERVER_ERROR: '❌ Server error. Please try again later.',
    INVALID_RESPONSE: '❌ Invalid server response. Please try again.',
  },

  // Loading messages
  LOADING: {
    THINKING: '🤔 AI Guru is thinking...',
    PROCESSING: '⏳ Processing your question...',
  },

  // Info messages
  INFO: {
    NO_HISTORY: 'No questions yet',
    EMPTY_ANSWER: 'No answer available',
    RETRY: 'Please try again',
  },
};

// ==========================================
// Validation Rules
// ==========================================

const VALIDATION_RULES = {
  QUESTION: {
    MIN_LENGTH: 5,
    MAX_LENGTH: 500,
    REGEX: /^[a-zA-Z0-9\s\?\.\!\,\-\(\)\&]+$/,
  },

  EMAIL: {
    REGEX: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,
  },

  DIFFICULTY: {
    VALID_VALUES: ['beginner', 'intermediate', 'advanced'],
  },
};

// ==========================================
// Regional Settings
// ==========================================

const LOCALE_CONFIG = {
  // Default locale
  DEFAULT_LOCALE: 'en-US',

  // Supported locales
  SUPPORTED_LOCALES: ['en-US', 'en-IN', 'hi-IN'],

  // Date format
  DATE_FORMAT: 'MM/DD/YYYY',

  // Time format
  TIME_FORMAT: 'HH:mm:ss',
};

// ==========================================
// Theme Colors
// ==========================================

const THEME_COLORS = {
  LIGHT: {
    PRIMARY: '#4f46e5',
    SECONDARY: '#7c3aed',
    SUCCESS: '#10b981',
    ERROR: '#ef4444',
    WARNING: '#f59e0b',
    INFO: '#3b82f6',
  },

  DARK: {
    PRIMARY: '#818cf8',
    SECONDARY: '#a78bfa',
    SUCCESS: '#34d399',
    ERROR: '#f87171',
    WARNING: '#fbbf24',
    INFO: '#60a5fa',
  },

  OCEAN: {
    PRIMARY: '#0369a1',
    SECONDARY: '#0284c7',
    SUCCESS: '#06b6d4',
    ERROR: '#dc2626',
    WARNING: '#ea580c',
    INFO: '#0284c7',
  },
};

// ==========================================
// Keyboard Shortcuts
// ==========================================

const KEYBOARD_SHORTCUTS = {
  SUBMIT: 'Ctrl+Enter / Cmd+Enter',
  FOCUS_INPUT: 'Alt+Q',
  CLEAR_INPUT: 'Alt+C',
  DARK_MODE: 'Alt+D',
};

// ==========================================
// Export Configuration
// ==========================================

if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    API_CONFIG,
    APP_CONFIG,
    UI_CONFIG,
    DIFFICULTY_LEVELS,
    SUBJECTS,
    MESSAGES,
    VALIDATION_RULES,
    LOCALE_CONFIG,
    THEME_COLORS,
    KEYBOARD_SHORTCUTS,
  };
}