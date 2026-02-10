/**
 * AI GURU - Advanced Theme and Configuration
 * Manages theming, dark mode, and user preferences
 */

// ==========================================
// Theme Manager
// ==========================================

const ThemeManager = {
  // Theme definitions
  themes: {
    light: {
      name: 'Light',
      colors: {
        primary: '#4f46e5',
        secondary: '#7c3aed',
        success: '#10b981',
        error: '#ef4444',
        warning: '#f59e0b',
        bgPrimary: '#f9fafb',
        bgSecondary: '#ffffff',
        textPrimary: '#1f2937',
        textSecondary: '#6b7280',
        borderColor: '#e5e7eb',
      },
    },
    dark: {
      name: 'Dark',
      colors: {
        primary: '#818cf8',
        secondary: '#a78bfa',
        success: '#34d399',
        error: '#f87171',
        warning: '#fbbf24',
        bgPrimary: '#111827',
        bgSecondary: '#1f2937',
        textPrimary: '#f9fafb',
        textSecondary: '#d1d5db',
        borderColor: '#374151',
      },
    },
    ocean: {
      name: 'Ocean',
      colors: {
        primary: '#0369a1',
        secondary: '#0284c7',
        success: '#06b6d4',
        error: '#dc2626',
        warning: '#ea580c',
        bgPrimary: '#f0f9ff',
        bgSecondary: '#e0f2fe',
        textPrimary: '#082f49',
        textSecondary: '#164e63',
        borderColor: '#7dd3fc',
      },
    },
  },

  currentTheme: 'light',

  /**
   * Initialize theme manager
   */
  init() {
    const saved = this.loadTheme();
    this.setTheme(saved || 'light');
  },

  /**
   * Set active theme
   */
  setTheme(themeName) {
    if (!this.themes[themeName]) {
      console.warn(`Theme ${themeName} not found`);
      return;
    }

    this.currentTheme = themeName;
    const theme = this.themes[themeName];

    // Apply CSS variables
    const root = document.documentElement;
    Object.entries(theme.colors).forEach(([key, value]) => {
      const varName = `--${this.camelToKebab(key)}`;
      root.style.setProperty(varName, value);
    });

    // Save preference
    this.saveTheme(themeName);

    // Dispatch event
    window.dispatchEvent(
      new CustomEvent('themeChanged', { detail: { theme: themeName } })
    );
  },

  /**
   * Toggle dark mode
   */
  toggleDarkMode() {
    const target = this.currentTheme === 'dark' ? 'light' : 'dark';
    this.setTheme(target);
  },

  /**
   * Save theme preference
   */
  saveTheme(themeName) {
    localStorage.setItem('aiGuru_theme', themeName);
  },

  /**
   * Load theme preference
   */
  loadTheme() {
    return localStorage.getItem('aiGuru_theme');
  },

  /**
   * Get current theme colors
   */
  getColors() {
    return this.themes[this.currentTheme].colors;
  },

  /**
   * Convert camelCase to kebab-case
   */
  camelToKebab(str) {
    return str.replace(/([a-z0-9]|(?=[A-Z]))/g, '$1-').toLowerCase();
  },
};

// ==========================================
// Analytics Manager
// ==========================================

const AnalyticsManager = {
  events: [],
  sessionId: this.generateSessionId(),

  /**
   * Track an event
   */
  trackEvent(eventName, data = {}) {
    const event = {
      name: eventName,
      timestamp: new Date().toISOString(),
      sessionId: this.sessionId,
      ...data,
    };

    this.events.push(event);

    // Send to backend if in production
    if (this.events.length % 10 === 0) {
      this.flushEvents();
    }
  },

  /**
   * Track question asked
   */
  trackQuestion(question, difficulty) {
    this.trackEvent('question_asked', {
      questionLength: question.length,
      difficulty,
    });
  },

  /**
   * Track answer received
   */
  trackAnswer(answerData) {
    this.trackEvent('answer_received', {
      topic: answerData.topic,
      confidence: answerData.confidence,
      responseTime: answerData.response_time_ms,
    });
  },

  /**
   * Send events to backend
   */
  async flushEvents() {
    if (this.events.length === 0) return;

    try {
      await fetch('/api/analytics', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ events: this.events }),
      });

      this.events = [];
    } catch (error) {
      console.error('Failed to send analytics:', error);
    }
  },

  /**
   * Generate unique session ID
   */
  generateSessionId() {
    return 'session_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
  },
};

// ==========================================
// Accessibility Manager
// ==========================================

const AccessibilityManager = {
  settings: {
    fontSize: 1,
    highContrast: false,
    reduceMotion: false,
    screenReader: false,
  },

  /**
   * Initialize accessibility settings
   */
  init() {
    this.loadSettings();
    this.applySettings();
    this.detectPreferences();
  },

  /**
   * Load settings
   */
  loadSettings() {
    const saved = localStorage.getItem('aiGuru_accessibility');
    if (saved) {
      this.settings = JSON.parse(saved);
    }
  },

  /**
   * Apply accessibility settings
   */
  applySettings() {
    const root = document.documentElement;

    // Font size
    root.style.fontSize = this.settings.fontSize * 16 + 'px';

    // High contrast
    if (this.settings.highContrast) {
      document.body.classList.add('high-contrast');
    } else {
      document.body.classList.remove('high-contrast');
    }

    // Reduce motion
    if (this.settings.reduceMotion) {
      document.body.classList.add('reduce-motion');
    } else {
      document.body.classList.remove('reduce-motion');
    }
  },

  /**
   * Detect system preferences
   */
  detectPreferences() {
    // Check for prefers-reduced-motion
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    if (prefersReducedMotion.matches) {
      this.settings.reduceMotion = true;
    }

    // Check for prefers-color-scheme
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)');
    if (prefersDark.matches && !localStorage.getItem('aiGuru_theme')) {
      ThemeManager.setTheme('dark');
    }
  },

  /**
   * Save settings
   */
  saveSettings() {
    localStorage.setItem('aiGuru_accessibility', JSON.stringify(this.settings));
  },

  /**
   * Increase font size
   */
  increaseFontSize() {
    if (this.settings.fontSize < 1.5) {
      this.settings.fontSize += 0.1;
      this.applySettings();
      this.saveSettings();
    }
  },

  /**
   * Decrease font size
   */
  decreaseFontSize() {
    if (this.settings.fontSize > 0.8) {
      this.settings.fontSize -= 0.1;
      this.applySettings();
      this.saveSettings();
    }
  },

  /**
   * Reset font size
   */
  resetFontSize() {
    this.settings.fontSize = 1;
    this.applySettings();
    this.saveSettings();
  },

  /**
   * Toggle high contrast
   */
  toggleHighContrast() {
    this.settings.highContrast = !this.settings.highContrast;
    this.applySettings();
    this.saveSettings();
  },
};

// ==========================================
// Export Functions
// ==========================================

/**
 * Generate PDF from answer
 */
async function generatePDF(question, answer) {
  try {
    const docHTML = `
      <html>
        <head>
          <title>AI GURU - Answer</title>
          <style>
            body { font-family: Arial, sans-serif; line-height: 1.6; margin: 20px; }
            h1 { color: #4f46e5; }
            .question { background: #f3f4f6; padding: 10px; border-radius: 5px; margin: 10px 0; }
            .answer { margin: 20px 0; }
          </style>
        </head>
        <body>
          <h1>AI GURU - Answer</h1>
          <div class="question">
            <strong>Q:</strong> ${answer}
          </div>
          <div class="answer">
            ${answer}
          </div>
          <p style="color: #999; font-size: 0.9em; margin-top: 30px;">
            Generated by AI GURU - 2026
          </p>
        </body>
      </html>
    `;

    // Note: Requires external PDF library like html2pdf
    // This is a placeholder for implementation
    console.log('PDF generation requested');
  } catch (error) {
    console.error('Error generating PDF:', error);
  }
}

/**
 * Share answer
 */
function shareAnswer(question, answer) {
  const text = `Q: ${question}\n\nA: ${answer}\n\nGenerated by AI GURU`;

  if (navigator.share) {
    navigator.share({
      title: 'AI GURU Answer',
      text: text,
    });
  } else {
    // Fallback: copy to clipboard
    navigator.clipboard.writeText(text);
    Notification.success('Answer copied to clipboard!');
  }
}

// ==========================================
// Initialize on DOM Load
// ==========================================

document.addEventListener('DOMContentLoaded', () => {
  ThemeManager.init();
  AccessibilityManager.init();
  AnalyticsManager.trackEvent('page_load');
});