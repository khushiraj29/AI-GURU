# 🎓 AI GURU Frontend - Complete File Structure

## 📋 Overview

This document outlines all the frontend files created for the AI GURU application with descriptions and functionalities.

---

## 📁 File Structure

```
frontend/
│
├── templates/
│   ├── index.html          ✅ Main application page
│   ├── about.html          ✅ About AI GURU information
│   └── faq.html            ✅ Frequently Asked Questions
│
├── static/
│   ├── script.js           ✅ Main application logic
│   ├── style.css           ✅ Main stylesheet
│   ├── utils.js            ✅ Utility functions library
│   ├── config.js           ✅ Theme & configuration
│   ├── constants.js        ✅ Application constants
│   └── notifications.css   ✅ Notification styles
│
├── README.md               ✅ Frontend documentation
├── .gitignore              ✅ Git ignore file
└── FRONTEND_STRUCTURE.md   ✅ This file
```

---

## 📄 File Descriptions

### HTML Templates (`templates/`)

#### **index.html** - Main Application
- **Purpose**: Primary user interface for AI GURU
- **Features**:
  - Difficulty level selector (Beginner/Intermediate/Advanced)
  - Question input with character counter (500 max)
  - Chat interface with status messages
  - Answer display with metadata
  - Question history section
  - Quick tips section
  - Professional responsive header and footer

- **Components**:
  - Header with branding
  - Difficulty selector dropdown
  - Question textarea with character counter
  - Ask button with loading state
  - Status indicator
  - Answer container with metadata display
  - History list for recent questions
  - Tips section
  - Footer

#### **about.html** - Project Information
- **Purpose**: Display information about AI GURU project
- **Sections**:
  - Project overview and objectives
  - Key features list
  - Supported subjects with descriptions
  - How it works (step-by-step)
  - Tips for best results
  - Technology stack
  - Call-to-action button

- **Subject Cards**:
  - Physics
  - Chemistry
  - Mathematics
  - Biology

#### **faq.html** - Frequently Asked Questions
- **Purpose**: Answer common user questions
- **Features**:
  - Expandable/collapsible FAQ items
  - Smooth animations
  - Organized Q&A pairs
  - Contact section
  - Responsive design

- **Topics Covered**:
  - What is AI GURU?
  - Who should use it?
  - Supported subjects
  - Answer accuracy
  - Difficulty levels
  - Question optimization
  - Response time
  - History storage
  - Exam usage
  - Performance tips
  - Pricing information

---

### CSS Files (`static/`)

#### **style.css** - Main Stylesheet (700+ lines)
- **Scope**: Complete styling for entire application
- **Features**:
  - CSS Variables for theming
  - Mobile-first responsive design
  - Dark mode support foundation
  - Smooth animations and transitions
  - Professional color scheme

- **Sections**:
  - Global styles and variables
  - Header styling
  - Container and layout
  - Difficulty selector
  - Chat section
  - Button styles
  - Status messages
  - Answer display
  - History section
  - Tips section
  - Footer
  - Responsive design (768px breakpoint)
  - Animations

- **Color Palette**:
  - Primary: #4f46e5 (Indigo)
  - Secondary: #7c3aed (Violet)
  - Success: #10b981 (Green)
  - Error: #ef4444 (Red)
  - Warning: #f59e0b (Amber)

#### **notifications.css** - Notification System
- **Purpose**: Styling for notifications
- **Features**:
  - Fixed positioning
  - Slide-in animation
  - Color-coded notifications (success, error, warning, info)
  - Mobile responsive

---

### JavaScript Files (`static/`)

#### **script.js** - Main Application Logic (300+ lines)
- **Purpose**: Core functionality and API integration
- **Functions**:
  - `askGuru()` - Main question submission handler
  - `displayAnswer()` - Format and display responses
  - `formatText()` - Text formatting with markdown support
  - `showStatus()` - Display status messages
  - `clearAnswerDisplay()` - Clear answer container
  - `addToHistory()` - Add questions to history
  - `loadHistory()` - Load history from storage
  - `updateHistoryDisplay()` - Update UI history list
  - `askFromHistory()` - Re-submit historical questions
  - `escapeHtml()` - XSS prevention
  - `formatDate()` - Date formatting utilities

- **Features**:
  - Full API error handling
  - Input validation
  - Character counting
  - Loading states
  - Question history management
  - Keyboard shortcuts (Ctrl/Cmd + Enter)
  - Smooth scrolling to answers
  - Auto-hiding status messages

#### **utils.js** - Utility Functions Library (400+ lines)
- **Purpose**: Reusable helper functions
- **Modules**:

  1. **Storage Utilities**
     - `Storage.set()` - Save to localStorage
     - `Storage.get()` - Retrieve from localStorage
     - `Storage.remove()` - Delete from localStorage
     - `Storage.clear()` - Clear all app data

  2. **API Utilities**
     - `API.request()` - Generic API request handler
     - `API.post()` - POST requests
     - `API.get()` - GET requests
     - `API.put()` - PUT requests
     - `API.delete()` - DELETE requests

  3. **Validation Utilities**
     - `Validation.isEmail()` - Email validation
     - `Validation.isMinLength()` - Length checking
     - `Validation.isMaxLength()` - Length checking
     - `Validation.isNotEmpty()` - Empty checking
     - `Validation.isAlphanumeric()` - Format validation
     - `Validation.validateQuestion()` - Question validation

  4. **String Utilities**
     - `StringUtils.truncate()` - Shorten strings
     - `StringUtils.capitalize()` - Capitalize first letter
     - `StringUtils.camelToKebab()` - Case conversion
     - `StringUtils.kebabToCamel()` - Case conversion
     - `StringUtils.slugify()` - URL-safe strings
     - `StringUtils.removeHtml()` - Strip HTML tags
     - `StringUtils.escapeHtml()` - HTML escape

  5. **Date Utilities**
     - `DateUtils.formatDate()` - Format dates
     - `DateUtils.getTimeAgo()` - Time since timestamp
     - `DateUtils.getUTCTimestamp()` - Get UTC time

  6. **DOM Utilities**
     - `DOM.getId()` - Get element by ID
     - `DOM.create()` - Create new elements
     - `DOM.addClass()` - Add classes
     - `DOM.removeClass()` - Remove classes
     - `DOM.setStyles()` - Set styles
     - `DOM.show()` / `DOM.hide()` - Toggle visibility
     - `DOM.on()` / `DOM.off()` - Event listeners

  7. **Array Utilities**
     - `ArrayUtils.unique()` - Remove duplicates
     - `ArrayUtils.shuffle()` - Randomize array
     - `ArrayUtils.flatten()` - Flatten nested arrays
     - `ArrayUtils.chunk()` - Split into chunks
     - `ArrayUtils.groupBy()` - Group by key

  8. **Notification System**
     - `Notification.show()` - Display notification
     - `Notification.success()` - Success notification
     - `Notification.error()` - Error notification
     - `Notification.warning()` - Warning notification
     - `Notification.info()` - Info notification

  9. **Performance Utilities**
     - `Performance.measure()` - Measure execution time
     - `Performance.debounce()` - Debounce function calls
     - `Performance.throttle()` - Throttle function calls

#### **config.js** - Theme & Configuration (350+ lines)
- **Purpose**: Application configuration and theme management
- **Modules**:

  1. **Theme Manager**
     - `ThemeManager.init()` - Initialize theme
     - `ThemeManager.setTheme()` - Change theme
     - `ThemeManager.toggleDarkMode()` - Toggle dark mode
     - **Available Themes**:
       - Light (default)
       - Dark
       - Ocean

  2. **Analytics Manager**
     - `AnalyticsManager.trackEvent()` - Track events
     - `AnalyticsManager.trackQuestion()` - Log questions
     - `AnalyticsManager.trackAnswer()` - Log answers
     - `AnalyticsManager.flushEvents()` - Send to backend
     - Session ID generation

  3. **Accessibility Manager**
     - `AccessibilityManager.init()` - Initialize accessibility
     - `AccessibilityManager.increaseFontSize()` - Increase text
     - `AccessibilityManager.decreaseFontSize()` - Decrease text
     - `AccessibilityManager.resetFontSize()` - Reset to default
     - `AccessibilityManager.toggleHighContrast()` - Toggle contrast
     - System preference detection

  4. **Export Functions**
     - `generatePDF()` - Generate PDF from answer
     - `shareAnswer()` - Share answer via native share

#### **constants.js** - Application Constants (300+ lines)
- **Purpose**: Centralized configuration and constants
- **Sections**:

  1. **API Configuration**
     - Base URL
     - Endpoints
     - Timeout settings
     - Retry configuration

  2. **Application Configuration**
     - App name and version
     - Environment settings
     - Feature flags
     - Debug mode

  3. **UI Configuration**
     - Question input limits
     - History limits
     - Animation settings
     - Notification durations
     - Metadata display options

  4. **Difficulty Levels**
     - Beginner
     - Intermediate
     - Advanced

  5. **Subjects List**
     - Physics
     - Chemistry
     - Mathematics
     - Biology
     - General

  6. **Messages & Strings**
     - Success messages
     - Error messages
     - Loading messages
     - Info messages

  7. **Validation Rules**
     - Question validation
     - Email validation
     - Difficulty validation

  8. **Locale Configuration**
     - Default locale
     - Supported languages
     - Date/time formats

  9. **Theme Colors**
     - Light theme colors
     - Dark theme colors
     - Ocean theme colors

  10. **Keyboard Shortcuts**
      - Submit: Ctrl/Cmd + Enter
      - Focus input: Alt + Q
      - Clear: Alt + C
      - Dark mode: Alt + D

---

## 🎨 Design System

### Color Palette
```
Primary:     #4f46e5 (Indigo)
Secondary:   #7c3aed (Violet)
Success:     #10b981 (Green)
Error:       #ef4444 (Red)
Warning:     #f59e0b (Amber)
Info:        #3b82f6 (Blue)
Background:  #f9fafb (Light Gray)
Surface:     #ffffff (White)
Text:        #1f2937 (Dark Gray)
```

### Typography
```
Font Family: Segoe UI, Tahoma, Geneva, Verdana, sans-serif
Base Size:   16px
Line Height: 1.6
```

### Spacing Scale
```
4px, 8px, 12px, 15px, 20px, 25px, 30px, 40px
```

---

## ✨ Key Features Implemented

### 1. **Core Functionality**
- ✅ Question submission with validation
- ✅ Answer display with formatting
- ✅ Metadata display (topic, confidence, response time)
- ✅ Difficulty level selection
- ✅ Character counter (500 max)
- ✅ Loading states and error handling

### 2. **User Experience**
- ✅ Responsive design (mobile-first)
- ✅ Smooth animations and transitions
- ✅ Question history (last 10 questions)
- ✅ Quick tips section
- ✅ Professional UI/UX

### 3. **Advanced Features**
- ✅ Multiple themes (Light/Dark/Ocean)
- ✅ Accessibility options
- ✅ Analytics tracking
- ✅ Keyboard shortcuts
- ✅ Local storage for history
- ✅ XSS prevention

### 4. **Pages**
- ✅ Home page with chat interface
- ✅ About page with project info
- ✅ FAQ page with expandable questions

---

## 🚀 Usage Example

### Minimal Setup
```html
<!-- Include scripts in order -->
<script src="/static/constants.js"></script>
<script src="/static/utils.js"></script>
<script src="/static/config.js"></script>
<script src="/static/script.js"></script>
<link rel="stylesheet" href="/static/style.css">
<link rel="stylesheet" href="/static/notifications.css">
```

### Basic Question Flow
```javascript
// User enters question and clicks button
// → askGuru() function is called
// → Question is validated
// → API request is made to /api/ask
// → Response is formatted and displayed
// → Question is added to history
// → Metadata is shown (topic, confidence, time)
```

### Keyboard Shortcuts
```
Ctrl/Cmd + Enter  → Submit question
Alt + Q           → Focus on input
Alt + C           → Clear input
Alt + D           → Toggle dark mode
```

---

## 📊 Statistics

| Component | Lines | Size |
|-----------|-------|------|
| style.css | 700+ | ~20KB |
| script.js | 300+ | ~12KB |
| utils.js | 400+ | ~15KB |
| config.js | 350+ | ~12KB |
| constants.js | 300+ | ~11KB |
| index.html | 150+ | ~6KB |
| about.html | 200+ | ~8KB |
| faq.html | 250+ | ~10KB |
| **TOTAL** | **2550+** | **~95KB** |

---

## 🔄 Version History

### v1.0.0 (Current)
- ✅ Initial release
- ✅ Core chat functionality
- ✅ Multiple themes
- ✅ Accessibility features
- ✅ Question history
- ✅ Analytics tracking
- ✅ Responsive design
- ✅ FAQ and About pages

---

## 📝 Notes

### Browser Support
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

### Performance Target
- First Contentful Paint: < 1s
- Time to Interactive: < 2s
- Largest Contentful Paint: < 2.5s

### Accessibility
- WCAG 2.1 Level A compliance
- Keyboard navigation support
- Screen reader compatible
- Color-blind friendly design

---

## 🎯 Future Enhancements

Potential improvements for future versions:
- [ ] Dark mode complete implementation
- [ ] Multi-language support
- [ ] Offline mode with service workers
- [ ] Progressive Web App (PWA) features
- [ ] User authentication and profiles
- [ ] Advanced analytics dashboard
- [ ] PDF export functionality
- [ ] Answer sharing and bookmarks
- [ ] Mobile app (React Native)
- [ ] Real-time collaboration features

---

## 📞 Support

For issues or questions:
1. Review the README.md in the frontend directory
2. Check the FAQ page (faq.html)
3. Review the About page (about.html)
4. Check browser console for errors

---

**Created as part of AI GURU Engineering Project**
**✨ Making education intelligent and accessible ✨**
