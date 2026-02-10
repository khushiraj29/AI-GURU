/**
 * AI GURU - Frontend JavaScript
 * Handles user interactions, API calls, and UI updates
 */

// ==========================================
// Global Variables & Configuration
// ==========================================

const API_BASE_URL = '/api';
let questionHistory = [];
const MAX_HISTORY = 10;

// Character counter
document.getElementById('question').addEventListener('input', function () {
  document.getElementById('char-count').textContent = this.value.length;
});

// ==========================================
// Main Function: Ask Guru
// ==========================================

async function askGuru() {
  const questionText = document.getElementById('question').value.trim();
  const difficulty = document.getElementById('difficulty').value;
  const askBtn = document.getElementById('askBtn');

  // Validation
  if (!questionText) {
    showStatus('Please enter a question!', 'error');
    return;
  }

  if (questionText.length > 500) {
    showStatus('Question is too long. Maximum 500 characters.', 'error');
    return;
  }

  // Disable button and show loading state
  askBtn.disabled = true;
  showStatus('🤔 AI Guru is thinking...', 'thinking');
  clearAnswerDisplay();

  try {
    // Make API request
    const response = await fetch(`${API_BASE_URL}/ask`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        question: questionText,
        difficulty: difficulty,
      }),
    });

    // Parse response
    const data = await response.json();

    if (data.success) {
      // Display answer
      displayAnswer(data);

      // Add to history
      addToHistory(questionText);

      // Clear input
      document.getElementById('question').value = '';
      document.getElementById('char-count').textContent = '0';

      // Show success message
      showStatus('✅ Answer ready!', 'success');
    } else {
      // Show error message
      showStatus(
        `⚠️ ${data.error || 'Unable to process question. Please try again.'}`,
        'error'
      );
    }
  } catch (error) {
    console.error('Error:', error);
    showStatus(
      '❌ Connection error. Please check your internet connection.',
      'error'
    );
  } finally {
    // Re-enable button
    askBtn.disabled = false;
  }
}

// ==========================================
// Display Functions
// ==========================================

/**
 * Display the answer and metadata
 */
function displayAnswer(data) {
  const answerContainer = document.getElementById('answer-container');
  const answerBox = document.getElementById('answer');
  const metadataBox = document.getElementById('metadata');

  // Format answer text
  const formattedAnswer = formatText(data.answer);
  answerBox.innerHTML = formattedAnswer;

  // Build metadata
  let metadataHTML = '';

  if (data.topic) {
    metadataHTML += `
      <div class="metadata-item">
        <div class="metadata-label">Topic</div>
        <div class="metadata-value">${escapeHtml(data.topic)}</div>
      </div>
    `;
  }

  if (data.confidence !== undefined) {
    const confidencePercent = Math.round(data.confidence * 100);
    metadataHTML += `
      <div class="metadata-item">
        <div class="metadata-label">Confidence</div>
        <div class="metadata-value">${confidencePercent}%</div>
      </div>
    `;
  }

  if (data.difficulty) {
    metadataHTML += `
      <div class="metadata-item">
        <div class="metadata-label">Difficulty</div>
        <div class="metadata-value">${escapeHtml(data.difficulty)}</div>
      </div>
    `;
  }

  if (data.response_time_ms !== undefined) {
    metadataHTML += `
      <div class="metadata-item">
        <div class="metadata-label">Response Time</div>
        <div class="metadata-value">${data.response_time_ms}ms</div>
      </div>
    `;
  }

  metadataBox.innerHTML = metadataHTML;

  // Show container
  answerContainer.classList.add('active');

  // Scroll to answer
  setTimeout(() => {
    answerContainer.scrollIntoView({ behavior: 'smooth' });
  }, 100);
}

/**
 * Format text with paragraph breaks and formatting
 */
function formatText(text) {
  let formatted = escapeHtml(text);

  // Convert markdown-like formatting
  // Bold: **text** -> <strong>text</strong>
  formatted = formatted.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');

  // Italic: *text* -> <em>text</em>
  formatted = formatted.replace(/\*(.+?)\*/g, '<em>$1</em>');

  // Line breaks to paragraphs
  formatted = formatted
    .split('\n')
    .map((para) => (para.trim() ? `<p>${para}</p>` : ''))
    .join('');

  // Numbered lists: 1. item -> <ol><li>item</li></ol>
  formatted = convertNumberedLists(formatted);

  // Bullet lists: - item -> <ul><li>item</li></ul>
  formatted = convertBulletLists(formatted);

  return formatted;
}

/**
 * Convert numbered lists to HTML
 */
function convertNumberedLists(text) {
  const pattern = /<p>(\d+)\.\s+(.+?)<\/p>/g;
  let result = text;
  let inList = false;

  result = result.replace(pattern, (match, num, content) => {
    const isFirstItem = num === '1';
    const closeTag = !isFirstItem && inList ? '' : '';
    const openTag = isFirstItem && !inList ? '<ol>' : '';

    inList = true;
    return `${openTag}<li>${content}</li>`;
  });

  // Close any open lists
  if (inList) {
    result += '</ol>';
  }

  return result;
}

/**
 * Convert bullet lists to HTML
 */
function convertBulletLists(text) {
  const pattern = /<p>-\s+(.+?)<\/p>/g;
  let inList = false;

  const result = text.replace(pattern, (match, content) => {
    if (!inList) {
      inList = true;
      return `<ul><li>${content}</li>`;
    }
    return `<li>${content}</li>`;
  });

  // Close any open lists
  return inList ? result + '</ul>' : result;
}

/**
 * Show status message
 */
function showStatus(message, type = 'info') {
  const statusEl = document.getElementById('status');
  statusEl.textContent = message;
  statusEl.className = `status-message active ${type}`;

  // Auto-hide success and error messages after 5 seconds
  if (type !== 'thinking') {
    setTimeout(() => {
      statusEl.classList.remove('active');
    }, 5000);
  }
}

/**
 * Clear answer display
 */
function clearAnswerDisplay() {
  document.getElementById('answer-container').classList.remove('active');
  document.getElementById('answer').innerHTML = '';
  document.getElementById('metadata').innerHTML = '';
}

// ==========================================
// History Management
// ==========================================

/**
 * Add question to history
 */
function addToHistory(question) {
  // Add to beginning of array
  questionHistory.unshift(question);

  // Keep only last MAX_HISTORY items
  if (questionHistory.length > MAX_HISTORY) {
    questionHistory.pop();
  }

  // Update UI
  updateHistoryDisplay();

  // Save to localStorage
  localStorage.setItem('aiGuruHistory', JSON.stringify(questionHistory));
}

/**
 * Load history from localStorage
 */
function loadHistory() {
  const saved = localStorage.getItem('aiGuruHistory');
  if (saved) {
    try {
      questionHistory = JSON.parse(saved);
      updateHistoryDisplay();
    } catch (e) {
      console.error('Error loading history:', e);
    }
  }
}

/**
 * Update history display
 */
function updateHistoryDisplay() {
  const historyList = document.getElementById('historyList');

  if (questionHistory.length === 0) {
    historyList.innerHTML = '<li class="empty">No questions yet</li>';
    return;
  }

  historyList.innerHTML = questionHistory
    .map(
      (q, index) =>
        `<li onclick="askFromHistory(${index})" title="Click to ask again">
        ${escapeHtml(q.substring(0, 60))}${q.length > 60 ? '...' : ''}
      </li>`
    )
    .join('');
}

/**
 * Ask a question from history
 */
function askFromHistory(index) {
  if (index >= 0 && index < questionHistory.length) {
    document.getElementById('question').value = questionHistory[index];
    document.getElementById('char-count').textContent =
      questionHistory[index].length;
    askGuru();
  }
}

// ==========================================
// Utility Functions
// ==========================================

/**
 * Escape HTML special characters
 */
function escapeHtml(text) {
  const map = {
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#039;',
  };
  return text.replace(/[&<>"']/g, (m) => map[m]);
}

/**
 * Format date for display
 */
function formatDate(date) {
  const now = new Date();
  const diff = Math.floor((now - date) / 1000);

  if (diff < 60) return 'Just now';
  if (diff < 3600) return `${Math.floor(diff / 60)}m ago`;
  if (diff < 86400) return `${Math.floor(diff / 3600)}h ago`;
  return date.toLocaleDateString();
}

// ==========================================
// Keyboard Shortcuts
// ==========================================

document.addEventListener('keydown', (e) => {
  // Ctrl/Cmd + Enter to submit
  if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
    const questionInput = document.getElementById('question');
    if (document.activeElement === questionInput) {
      askGuru();
    }
  }
});

// ==========================================
// Initialization
// ==========================================

document.addEventListener('DOMContentLoaded', () => {
  loadHistory();
  console.log('AI GURU Frontend initialized');
});
