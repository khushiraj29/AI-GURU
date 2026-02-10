/**
 * AI GURU - Gamified Frontend Logic Enhanced
 * Dashboard with authentication, streaks, dynamic quizzes, and leaderboard
 */

// ==========================================
// Global Variables
// ==========================================

let currentUser = null;
let sessionToken = null;
let currentQuiz = null;
let quizAnswers = {};

// ==========================================
// Session Management - PRIORITY
// ==========================================

window.addEventListener('load', async () => {
    sessionToken = localStorage.getItem('sessionToken');
    
    if (!sessionToken) {
        window.location.href = '/login';
        return;
    }

    // Verify session is still valid
    try {
        const response = await fetch(`/api/auth/verify?session_token=${sessionToken}`);
        const data = await response.json();
        
        if (!data.success) {
            localStorage.removeItem('sessionToken');
            localStorage.removeItem('username');
            window.location.href = '/login';
            return;
        }

        currentUser = data.username;
        const profile = data.profile;
        
        // Update UI with user info
        document.getElementById('userName').textContent = profile.name || currentUser;
        
        // Load user stats
        loadUserStats();
        loadLeaderboard();
        
    } catch (error) {
        console.error('Session verification error:', error);
        window.location.href = '/login';
    }
});

async function loadUserStats() {
    try {
        const response = await fetch(`/api/quiz/stats?session_token=${sessionToken}`);
        const data = await response.json();
        
        if (data.success) {
            const stats = data.stats;
            document.getElementById('currentStreak').textContent = stats.current_streak || 0;
            document.getElementById('totalPoints').textContent = stats.total_points || 0;
            document.getElementById('questionsAsked').textContent = stats.total_questions_attempted || 0;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

async function logout() {
    try {
        const response = await fetch('/api/auth/logout', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_token: sessionToken
            })
        });

        if (response.ok) {
            localStorage.removeItem('sessionToken');
            localStorage.removeItem('username');
            window.location.href = '/login';
        }
    } catch (error) {
        console.error('Logout error:', error);
    }
}

// ==========================================
// Initialization
// ==========================================

document.addEventListener('DOMContentLoaded', () => {
    const questionInput = document.getElementById('question');
    if (questionInput) {
        questionInput.addEventListener('input', updateCharCounter);
    }
});

// ==========================================
// User Profile Management
// ==========================================

function toggleProfileMenu() {
  const menu = document.getElementById('profileMenu');
  menu.style.display = menu.style.display === 'none' ? 'block' : 'none';
}

function editProfile() {
  alert('Profile editing coming soon!');
  toggleProfileMenu();
}

function saveProfile() {
  alert('Profile save coming soon!');
  closeModal('profileModal');
}

function closeModal(modalId) {
  document.getElementById(modalId).style.display = 'none';
}

function viewStats() {
  alert('Statistics view coming soon!');
  toggleProfileMenu();
}

function viewAchievements() {
  alert('Achievements view coming soon!');
  toggleProfileMenu();
}

// ==========================================
// Stats Updates
// ==========================================

function updateAllStats() {
  document.getElementById('currentStreak').textContent = currentUser.streak;
  document.getElementById('totalPoints').textContent = currentUser.points;
  document.getElementById('questionsAsked').textContent = currentUser.questions;
  document.getElementById('userRank').textContent = '#' + (Math.floor(currentUser.points / 50) + 1);
  document.getElementById('dailyCount').textContent = currentUser.dailyCount;
  
  // Update next milestone
  const nextPoints = (Math.floor((currentUser.points + 1) / 50) + 1) * 50;
  const pointsNeeded = nextPoints - currentUser.points;
  document.getElementById('nextMilestone').textContent = `Earn ${pointsNeeded} more points to reach ${nextPoints}!`;
}

function addPoints(points) {
  currentUser.points += points;
  currentUser.dailyCount += 1;
  localStorage.setItem('points', currentUser.points);
  localStorage.setItem('dailyCount', currentUser.dailyCount);
  updateAllStats();
  checkAchievements();
}

function updateStreak() {
  const today = new Date().toDateString();
  const lastActive = localStorage.getItem('lastActiveDate');
  
  if (lastActive !== today) {
    const yesterday = new Date();
    yesterday.setDate(yesterday.getDate() - 1);
    
    if (lastActive === yesterday.toDateString()) {
      currentUser.streak += 1;
    } else {
      currentUser.streak = 1;
    }
    
    localStorage.setItem('lastActiveDate', today);
    localStorage.setItem('streak', currentUser.streak);
  }
  
  updateAllStats();
}

// ==========================================
// Tab Switching
// ==========================================

function switchTab(tabName) {
  // Hide all tabs
  document.querySelectorAll('.tab-content').forEach(tab => {
    tab.classList.remove('active');
  });
  
  // Remove active from all buttons
  document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.classList.remove('active');
  });
  
  // Show selected tab
  const tabElement = document.getElementById(tabName + '-tab');
  if (tabElement) {
    tabElement.classList.add('active');
  }
  
  if (event.target) {
    event.target.classList.add('active');
  }
  
  // Load content if it's the daily quiz tab
  if (tabName === 'daily-quiz') {
    loadQuizTopics();
  }
}

// ==========================================
// DYNAMIC QUIZ GENERATION
// ==========================================

async function loadQuizTopics() {
    const quizContent = document.getElementById('daily-quiz-tab');
    
    if (!quizContent.innerHTML.includes('subject-selector')) {
        // Create quiz generator UI
        quizContent.innerHTML = `
            <div class="quiz-generator" style="padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; color: white;">
                <h2>📝 Dynamic Quiz Generator</h2>
                
                <div class="quiz-selector" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin: 20px 0;">
                    <div class="selector-group" style="display: flex; flex-direction: column;">
                        <label for="quiz-subject" style="margin-bottom: 8px; font-weight: 600; color: white;">Select Subject:</label>
                        <select id="quiz-subject" onchange="onSubjectChange()" style="padding: 10px; border: none; border-radius: 5px; font-size: 14px; background: white; color: #333;">
                            <option value="">-- Choose a subject --</option>
                            <option value="physics">Physics</option>
                            <option value="chemistry">Chemistry</option>
                            <option value="mathematics">Mathematics</option>
                        </select>
                    </div>

                    <div class="selector-group" style="display: flex; flex-direction: column;">
                        <label for="quiz-standard" style="margin-bottom: 8px; font-weight: 600; color: white;">Select Standard:</label>
                        <select id="quiz-standard" onchange="onStandardChange()" style="padding: 10px; border: none; border-radius: 5px; font-size: 14px; background: white; color: #333;">
                            <option value="">-- Choose a standard --</option>
                            <option value="11">Class 11</option>
                            <option value="12">Class 12</option>
                        </select>
                    </div>

                    <div class="selector-group" style="display: flex; flex-direction: column;">
                        <label for="quiz-chapter" style="margin-bottom: 8px; font-weight: 600; color: white;">Select Chapter/Topic:</label>
                        <select id="quiz-chapter" style="padding: 10px; border: none; border-radius: 5px; font-size: 14px; background: white; color: #333;">
                            <option value="">-- Choose a chapter --</option>
                        </select>
                    </div>

                    <div class="selector-group" style="display: flex; flex-direction: column;">
                        <label for="quiz-questions" style="margin-bottom: 8px; font-weight: 600; color: white;">Number of Questions:</label>
                        <select id="quiz-questions" style="padding: 10px; border: none; border-radius: 5px; font-size: 14px; background: white; color: #333;">
                            <option value="5">5 Questions</option>
                            <option value="10" selected>10 Questions</option>
                            <option value="15">15 Questions</option>
                            <option value="20">20 Questions</option>
                        </select>
                    </div>
                </div>

                <button class="generate-btn" onclick="generateQuiz()" style="padding: 12px 30px; background: white; color: #667eea; border: none; border-radius: 5px; font-weight: 600; cursor: pointer; transition: transform 0.2s; font-size: 16px;">
                    🚀 Generate My Quiz
                </button>

                <div id="quiz-container" style="display:none;"></div>
                <div id="quiz-loading" style="display:none; text-align: center; color: white;"><p>Generating your personalized quiz...</p></div>
                <div id="quiz-error" style="display:none; color: red; padding: 10px; background: #ffe0e0; border-radius: 5px;"></div>
            </div>
        `;
    }
}

async function onSubjectChange() {
    const subject = document.getElementById('quiz-subject').value;
    const standard = document.getElementById('quiz-standard').value;
    
    if (subject && standard) {
        await loadChapters(subject, standard);
    }
}

async function onStandardChange() {
    const subject = document.getElementById('quiz-subject').value;
    const standard = document.getElementById('quiz-standard').value;
    
    if (subject && standard) {
        await loadChapters(subject, standard);
    }
}

async function loadChapters(subject, standard) {
    try {
        document.getElementById('quiz-error').style.display = 'none';
        
        const response = await fetch(
            `/api/quiz/topics?session_token=${sessionToken}&subject=${subject}&standard=${standard}`
        );
        const data = await response.json();
        
        if (data.success && data.chapters) {
            const chapterSelect = document.getElementById('quiz-chapter');
            chapterSelect.innerHTML = '<option value="">-- Choose a chapter --</option>';
            
            data.chapters.forEach((chapter, index) => {
                const option = document.createElement('option');
                option.value = index;
                option.textContent = `${chapter.name} (${chapter.topics.length} topics)`;
                chapterSelect.appendChild(option);
            });
        } else {
            showQuizError(data.error || 'Failed to load chapters');
        }
    } catch (error) {
        console.error('Error loading chapters:', error);
        showQuizError('Error loading chapters. Please try again.');
    }
}

async function generateQuiz() {
    const subject = document.getElementById('quiz-subject').value;
    const standard = document.getElementById('quiz-standard').value;
    const chapterId = document.getElementById('quiz-chapter').value;
    const numQuestions = document.getElementById('quiz-questions').value;

    if (!subject || !standard || chapterId === '') {
        showQuizError('Please select subject, standard, and chapter');
        return;
    }

    document.getElementById('quiz-loading').style.display = 'block';
    document.getElementById('quiz-error').style.display = 'none';

    try {
        const response = await fetch('/api/quiz/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_token: sessionToken,
                subject: subject,
                standard: standard,
                chapter_id: parseInt(chapterId),
                num_questions: parseInt(numQuestions)
            })
        });

        const data = await response.json();
        document.getElementById('quiz-loading').style.display = 'none';

        if (data.success) {
            currentQuiz = data;
            quizAnswers = {};
            displayQuiz(data);
        } else {
            showQuizError(data.error || 'Failed to generate quiz');
        }
    } catch (error) {
        console.error('Error generating quiz:', error);
        document.getElementById('quiz-loading').style.display = 'none';
        showQuizError('Error generating quiz. Please try again.');
    }
}

function displayQuiz(quizData) {
    let html = `
        <div style="background: white; padding: 20px; border-radius: 8px; margin-top: 20px;">
            <h3>📋 Quiz: ${quizData.subject.toUpperCase()} - Class ${quizData.standard}</h3>
            <p>Questions: ${quizData.total_questions}</p>
    `;

    quizData.questions.forEach((question, index) => {
        html += `
            <div style="padding: 20px; margin: 15px 0; background: #f9f9f9; border-radius: 5px; border-left: 4px solid #667eea;">
                <div style="font-weight: 600; margin-bottom: 15px; color: #333;">
                    <strong>Q${index + 1}:</strong> ${question.question}
                </div>
                <div style="display: flex; flex-direction: column; gap: 10px;">
        `;

        question.options.forEach((option, optIndex) => {
            html += `
                <label style="display: flex; align-items: center; padding: 10px; background: white; border: 1px solid #ddd; border-radius: 5px; cursor: pointer; transition: all 0.3s;">
                    <input type="radio" name="question_${index}" value="${optIndex}" 
                           onchange="selectAnswer(${index}, ${optIndex})" style="margin-right: 10px; cursor: pointer;">
                    <span>${option}</span>
                </label>
            `;
        });

        html += `
                </div>
            </div>
        `;
    });

    html += `
        <button onclick="submitQuiz()" style="padding: 12px 30px; margin-right: 10px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: none; border-radius: 5px; cursor: pointer; font-weight: 600; font-size: 16px;">
            ✅ Submit Quiz
        </button>
        <button onclick="resetQuiz()" style="padding: 12px 30px; background: #999; color: white; border: none; border-radius: 5px; cursor: pointer; font-weight: 600; font-size: 16px;">
            🔄 Reset
        </button>
        </div>
    `;

    document.getElementById('quiz-container').innerHTML = html;
    document.getElementById('quiz-container').style.display = 'block';
    document.querySelector('.quiz-generator').style.display = 'none';
}

function selectAnswer(questionIndex, optionIndex) {
    quizAnswers[questionIndex] = optionIndex;
}

async function submitQuiz() {
    if (Object.keys(quizAnswers).length !== currentQuiz.total_questions) {
        showQuizError('Please answer all questions before submitting');
        return;
    }

    const answers = Object.entries(quizAnswers).map(([qId, optId]) => ({
        question_id: parseInt(qId),
        selected_option: optId
    }));

    try {
        const response = await fetch('/api/quiz/submit', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_token: sessionToken,
                quiz_id: currentQuiz.quiz_id,
                answers: answers
            })
        });

        const data = await response.json();

        if (data.success) {
            displayQuizResults(data);
            loadUserStats();  // Refresh stats
        } else {
            showQuizError(data.error || 'Failed to submit quiz');
        }
    } catch (error) {
        console.error('Error submitting quiz:', error);
        showQuizError('Error submitting quiz. Please try again.');
    }
}

function displayQuizResults(results) {
    let html = `
        <div style="background: white; padding: 20px; border-radius: 8px; margin-top: 20px; text-align: center;">
            <h2>🎉 Quiz Complete!</h2>
            <div style="font-size: 48px; font-weight: bold; color: #667eea; margin: 20px 0;">${results.percentage}%</div>
            <div style="margin: 20px 0; font-size: 16px; color: #666;">
                <p><strong>Correct Answers:</strong> ${results.correct_answers}/${results.total_questions}</p>
                <p><strong>Points Earned:</strong> +${results.total_points} 🌟</p>
                <p>${results.message}</p>
            </div>
            <button onclick="resetQuiz()" style="padding: 12px 30px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: none; border-radius: 5px; cursor: pointer; font-weight: 600; font-size: 16px; margin-top: 20px;">
                📝 Try Another Quiz
            </button>
        </div>
    `;

    document.getElementById('quiz-container').innerHTML = html;
}

function resetQuiz() {
    const quizContainer = document.querySelector('.quiz-generator');
    if (quizContainer) {
        quizContainer.style.display = 'block';
    }
    document.getElementById('quiz-container').style.display = 'none';
    document.getElementById('quiz-container').innerHTML = '';
    quizAnswers = {};
    currentQuiz = null;
    
    // Reset form
    document.getElementById('quiz-subject').value = '';
    document.getElementById('quiz-standard').value = '';
    const chapterSelect = document.getElementById('quiz-chapter');
    if (chapterSelect) {
        chapterSelect.innerHTML = '<option value="">-- Choose a chapter --</option>';
    }
}

function showQuizError(message) {
    const errorDiv = document.getElementById('quiz-error');
    if (errorDiv) {
        errorDiv.textContent = message;
        errorDiv.style.display = 'block';
    }
}

async function loadLeaderboard() {
    try {
        const response = await fetch(`/api/auth/leaderboard?session_token=${sessionToken}`);
        const data = await response.json();
        
        if (data.success && data.leaderboard) {
            const tableBody = document.getElementById('pointsLeaderboardBody');
            if (tableBody) {
                tableBody.innerHTML = '';
                
                data.leaderboard.forEach((user, index) => {
                    const row = `
                        <tr>
                            <td>#${index + 1}</td>
                            <td>${user.username}</td>
                            <td>${user.stats?.total_points || 0}</td>
                            <td>${user.stats?.quizzes_taken || 0}</td>
                        </tr>
                    `;
                    tableBody.innerHTML += row;
                });
            }
        }
    } catch (error) {
        console.error('Error loading leaderboard:', error);
    }
}

// ==========================================
// Question Input
// ==========================================

function updateCharCounter() {
  const count = document.getElementById('question').value.length;
  document.getElementById('char-count').textContent = count;
}

// ==========================================
// Ask Guru Function
// ==========================================

async function askGuru() {
  const questionText = document.getElementById('question').value.trim();
  const difficulty = document.getElementById('difficulty').value;
  const askBtn = document.getElementById('askBtn');

  if (!questionText) {
    showNotification('Please enter a question!', 'error');
    return;
  }

  if (questionText.length > 500) {
    showNotification('Question too long!', 'error');
    return;
  }

  // Check if question is within syllabus
  if (!isWithinSyllabus(questionText)) {
    showNotification(
      '❌ Questions must be from Indian 11th-12th standard curriculum (Physics, Chemistry, Maths, Biology). Please ask about JEE/NEET or Board exam topics! 📚',
      'error'
    );
    return;
  }

  askBtn.disabled = true;
  showStatus('🤔 AI Guru is thinking...', 'thinking');
  clearAnswerDisplay();
  updateStreak();

  try {
    const response = await fetch('/api/ask', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ question: questionText, difficulty })
    });

    const data = await response.json();

    if (data.success) {
      displayAnswer(data);
      addPoints(5); // 5 points for each question
      document.getElementById('question').value = '';
      document.getElementById('char-count').textContent = '0';
      showStatus('✅ Answer ready!', 'success');
      
      setTimeout(() => {
        showNotification('🔥 Streak maintained! Keep it up!', 'success');
      }, 1000);
    } else {
      showStatus(data.error || '⚠️ Unable to process question', 'error');
    }
  } catch (error) {
    showStatus('❌ Connection error. Check internet.', 'error');
  } finally {
    askBtn.disabled = false;
  }
}

// ==========================================
// Answer Display
// ==========================================

function displayAnswer(data) {
  const answerContainer = document.getElementById('answer-container');
  const answerBox = document.getElementById('answer');
  const metadataBox = document.getElementById('metadata');

  answerBox.innerHTML = formatText(data.answer);

  let metadataHTML = '';
  if (data.topic) {
    metadataHTML += `
      <div class="metadata-item">
        <div class="metadata-label">📚 Topic</div>
        <div class="metadata-value">${data.topic}</div>
      </div>
    `;
  }

  if (data.confidence !== undefined) {
    const conf = Math.round(data.confidence * 100);
    metadataHTML += `
      <div class="metadata-item">
        <div class="metadata-label">✅ Confidence</div>
        <div class="metadata-value">${conf}%</div>
      </div>
    `;
  }

  if (data.response_time_ms !== undefined) {
    metadataHTML += `
      <div class="metadata-item">
        <div class="metadata-label">⚡ Time</div>
        <div class="metadata-value">${data.response_time_ms}ms</div>
      </div>
    `;
  }

  metadataBox.innerHTML = metadataHTML;
  answerContainer.classList.add('active');
  answerContainer.scrollIntoView({ behavior: 'smooth' });
}

function formatText(text) {
  let formatted = escapeHtml(text);
  formatted = formatted.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  formatted = formatted.replace(/\*(.+?)\*/g, '<em>$1</em>');
  formatted = formatted.split('\n')
    .map(p => p.trim() ? `<p>${p}</p>` : '')
    .join('');
  return formatted;
}

function escapeHtml(text) {
  const map = {
    '&': '&amp;', '<': '&lt;', '>': '&gt;',
    '"': '&quot;', "'": '&#039;'
  };
  return text.replace(/[&<>"']/g, m => map[m]);
}

function clearAnswerDisplay() {
  document.getElementById('answer-container').classList.remove('active');
  document.getElementById('answer').innerHTML = '';
  document.getElementById('metadata').innerHTML = '';
}

function showStatus(message, type) {
  const statusEl = document.getElementById('status');
  statusEl.textContent = message;
  statusEl.className = `status-message active ${type}`;
  
  if (type !== 'thinking') {
    setTimeout(() => {
      statusEl.classList.remove('active');
    }, 4000);
  }
}

// ==========================================
// Daily Quiz
// ==========================================

async function loadQuiz(subject) {
  try {
    const response = await fetch(`/api/quiz?subject=${subject}_class_11`);
    const data = await response.json();

    if (data.success) {
      currentQuiz = data.quiz;
      displayQuiz(data.quiz);
    } else {
      showNotification('Quiz not available for this subject', 'error');
    }
  } catch (error) {
    showNotification('Failed to load quiz', 'error');
  }
}

function displayQuiz(quiz) {
  document.querySelector('.quiz-selector').style.display = 'none';
  document.getElementById('quiz-container').style.display = 'block';
  
  document.getElementById('quiz-question').innerHTML = `
    <div>❓ ${quiz.question}</div>
  `;

  const optionsHTML = quiz.options.map((opt, idx) => `
    <div class="quiz-option" onclick="selectAnswer(${idx})">
      ${String.fromCharCode(65 + idx)}) ${opt}
    </div>
  `).join('');

  document.getElementById('quiz-options').innerHTML = optionsHTML;
  document.getElementById('quiz-result').style.display = 'none';
  selectedAnswer = null;
}

function selectAnswer(index) {
  selectedAnswer = index;
  document.querySelectorAll('.quiz-option').forEach(opt => {
    opt.classList.remove('selected');
  });
  document.querySelectorAll('.quiz-option')[index].classList.add('selected');
}

async function submitQuizAnswer() {
  if (selectedAnswer === null) {
    showNotification('Please select an answer!', 'error');
    return;
  }

  try {
    const response = await fetch('/api/quiz/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        quiz_id: currentQuiz.id,
        answer_index: selectedAnswer,
        user_id: currentUser.id
      })
    });

    const data = await response.json();
    displayQuizResult(data);
  } catch (error) {
    showNotification('Failed to submit answer', 'error');
  }
}

function displayQuizResult(data) {
  const resultDiv = document.getElementById('quiz-result');
  resultDiv.className = `quiz-result ${data.correct ? 'correct' : 'incorrect'}`;
  
  let points = 0;
  if (data.correct) {
    points = 10;
    addPoints(points);
    resultDiv.innerHTML = `
      <div>✅ Correct!</div>
      <div>+${points} Points 🎉</div>
      <div style="margin-top: 10px; font-size: 0.9em;">${data.explanation}</div>
    `;
  } else {
    resultDiv.innerHTML = `
      <div>❌ Incorrect</div>
      <div>Correct answer: ${data.correct_answer}</div>
      <div style="margin-top: 10px; font-size: 0.9em;">${data.explanation}</div>
    `;
  }

  resultDiv.style.display = 'block';
  document.getElementById('submitQuizBtn').style.display = 'none';

  setTimeout(() => {
    document.querySelector('.quiz-selector').style.display = 'block';
    document.getElementById('quiz-container').style.display = 'none';
    selectedAnswer = null;
  }, 5000);
}

// ==========================================
// Leaderboard
// ==========================================

function switchLeaderboard(type) {
  document.querySelectorAll('.leaderboard-content').forEach(el => {
    el.classList.remove('active');
  });
  document.querySelectorAll('.lb-tab-btn').forEach(btn => {
    btn.classList.remove('active');
  });

  document.getElementById(type + '-leaderboard').classList.add('active');
  event.target.classList.add('active');

  loadLeaderboard(type);
}

async function loadLeaderboard(type) {
  try {
    const response = await fetch(`/api/leaderboard?type=${type}`);
    const data = await response.json();

    if (data.success) {
      displayLeaderboard(data.leaderboard, type);
    }
  } catch (error) {
    showNotification('Failed to load leaderboard', 'error');
  }
}

function displayLeaderboard(leaderboard, type) {
  const tbody = document.getElementById(
    type === 'points' ? 'pointsLeaderboardBody' : 'streakLeaderboardBody'
  );

  tbody.innerHTML = leaderboard.map(user => {
    if (type === 'points') {
      return `
        <tr>
          <td>${getMedalEmoji(user.rank)} ${user.rank}</td>
          <td>${user.name}${user.user_id === currentUser.id ? ' (You)' : ''}</td>
          <td>⭐ ${user.points}</td>
          <td>🔥 ${user.streak}</td>
          <td>📚 ${user.questions}</td>
        </tr>
      `;
    } else {
      return `
        <tr>
          <td>${getMedalEmoji(user.rank)} ${user.rank}</td>
          <td>${user.name}${user.user_id === currentUser.id ? ' (You)' : ''}</td>
          <td>🔥 ${user.streak}</td>
          <td>🏆 ${user.longest_streak}</td>
          <td>⭐ ${user.points}</td>
        </tr>
      `;
    }
  }).join('');
}

function getMedalEmoji(rank) {
  if (rank === 1) return '🥇';
  if (rank === 2) return '🥈';
  if (rank === 3) return '🥉';
  return rank;
}

// ==========================================
// Utility Functions
// ==========================================

function showNotification(message, type) {
  // Simple alert for now (can be enhanced with toast notifications)
  console.log(`[${type.toUpperCase()}] ${message}`);
  
  // Show as status message
  const status = document.getElementById('status');
  if (status) {
    showStatus(message, type);
  }
}

function addToFavorite() {
  showNotification('💾 Answer saved!', 'success');
}

function shareAnswer() {
  const answer = document.getElementById('answer').innerText;
  if (navigator.share) {
    navigator.share({
      title: 'AI GURU Answer',
      text: answer
    });
  } else {
    navigator.clipboard.writeText(answer);
    showNotification('📋 Answer copied!', 'success');
  }
}

function checkAchievements() {
  // Check for achievements
  if (currentUser.points === 100) {
    showNotification('🎖️ Achievement Unlocked: Century! 100 points reached!', 'success');
  }
  
  if (currentUser.streak === 7) {
    showNotification('🔥 Achievement Unlocked: Week Warrior! 7 day streak!', 'success');
  }
}

// ==========================================
// Syllabus Validation (Client-side check)
// ==========================================

function isWithinSyllabus(question) {
  const question_lower = question.toLowerCase();
  
  // Allowed subjects and topics
  const physics_11 = ['kinematics', 'dynamics', 'newton', 'work energy', 'circular motion', 'gravitation'];
  const physics_12 = ['electricity', 'magnetism', 'optics', 'nuclear', 'semiconductor'];
  
  const chemistry_11 = ['atomic structure', 'periodic table', 'chemical bonding', 'redox', 'alkali', 'halogen'];
  const chemistry_12 = ['coordination', 'organic', 'polymer', 'electro'];
  
  const maths_11 = ['sets', 'functions', 'trigonometry', 'calculus', 'series', 'binomial'];
  const maths_12 = ['matrices', 'determinants', 'integration', 'vectors', '3d geometry'];
  
  const biology_11 = ['cell', 'photosynthesis', 'respiration', 'digestion', 'nervous system'];
  const biology_12 = ['reproduction', 'genetics', 'biotechnology', 'immunity', 'evolution'];
  
  const jee_neet = ['jee', 'neet', 'iit', 'competitive exam', 'cbse', 'board'];
  
  const allTopics = [
    ...physics_11, ...physics_12,
    ...chemistry_11, ...chemistry_12,
    ...maths_11, ...maths_12,
    ...biology_11, ...biology_12,
    ...jee_neet
  ];
  
  return allTopics.some(topic => question_lower.includes(topic));
}