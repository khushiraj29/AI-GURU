# 🎓 AI GURU Frontend

Professional and user-friendly frontend for the AI GURU educational assistant application.

## 📁 File Structure

```
frontend/
├── templates/           # HTML templates
│   ├── index.html      # Main application page
│   ├── about.html      # About AI GURU
│   └── faq.html        # Frequently Asked Questions
└── static/             # Static assets
    ├── style.css       # Main stylesheet
    ├── script.js       # Main application logic
    ├── utils.js        # Utility functions
    ├── config.js       # Theme and configuration
    └── notifications.css # Notification styles
```

## 🎨 Features

### 1. **Responsive Design**
- Mobile-first approach
- Seamless experience on all devices
- Touch-friendly interface

### 2. **User Interface**
- Modern and intuitive design
- Clean, minimalist layout
- Gradient backgrounds and smooth animations
- Professional color scheme

### 3. **Core Functionality**
- Real-time question answering
- Difficulty level selection (Beginner/Intermediate/Advanced)
- Answer metadata display (Topic, Confidence, Response Time)
- Question history tracking
- Character counter for questions

### 4. **Advanced Features**
- **Theme Management**: Light, Dark, and Ocean themes
- **Accessibility**: Font size adjustment, high contrast mode, reduced motion
- **Analytics Tracking**: User engagement and performance metrics
- **Local Storage**: Questions history persisted in browser
- **Keyboard Shortcuts**: Ctrl/Cmd + Enter to submit

### 5. **Navigation Pages**
- **Home (index.html)**: Main chat interface
- **About (about.html)**: Project information
- **FAQ (faq.html)**: Expandable Q&A section

## 🚀 Getting Started

### Requirements
- Modern web browser (Chrome, Firefox, Safari, Edge)
- Backend server running on `http://localhost:5000` (default)

### Installation

1. **Clone the project**
```bash
git clone <repository-url>
cd AI-GURU
```

2. **Start the backend server**
```bash
cd backend
python app.py
```

3. **Open in browser**
- Navigate to `http://localhost:5000`
- Application will load automatically

## 📖 Usage

### Asking a Question

1. **Select Difficulty Level**
   - Beginner: Simple, easy-to-understand explanations
   - Intermediate: Detailed explanations with formulas (Default)
   - Advanced: In-depth analysis with complex derivations

2. **Type Your Question**
   - Use the textarea input
   - Maximum 500 characters
   - Be specific for better answers

3. **Submit Question**
   - Click "Ask Guru 🚀" button
   - Or use keyboard shortcut: Ctrl/Cmd + Enter

4. **View Answer**
   - Formatted answer with proper structure
   - Metadata showing topic, confidence, and response time
   - Smooth animations and clear typography

### Using Question History

- Recent questions automatically saved
- Click any history item to re-ask
- Last 10 questions retained
- History persisted in browser local storage

### Customization

#### Change Theme
```javascript
// In browser console
ThemeManager.setTheme('dark');  // or 'light', 'ocean'
```

#### Adjust Font Size
```javascript
AccessibilityManager.increaseFontSize();
AccessibilityManager.decreaseFontSize();
AccessibilityManager.resetFontSize();
```

#### Toggle Accessibility Features
```javascript
AccessibilityManager.toggleHighContrast();
```

## 🛠️ Development

### HTML Structure
- **index.html**: Main chat interface with all interactive elements
- **about.html**: Information about AI GURU with subject cards
- **faq.html**: Expandable FAQ section with JavaScript toggle functionality

### CSS Organization
- **style.css**: Comprehensive styling with:
  - CSS Variables for theming
  - Mobile-responsive design
  - Animations and transitions
  - Component-based styling

### JavaScript Modules

#### **script.js** - Main Application Logic
- Question submission and validation
- API communication with backend
- Answer display and formatting
- History management
- Character counting
- Keyboard shortcuts

#### **utils.js** - Utility Functions
- Storage utilities
- API request helpers
- Input validation functions
- String manipulation
- DOM utilities
- Array utilities
- Notification system

#### **config.js** - Configuration & Theme
- Theme manager (Light/Dark/Ocean)
- Analytics tracking
- Accessibility management
- Export and sharing functionality

## 🎯 API Integration

### Question Endpoint
```
POST /api/ask
Content-Type: application/json

{
  "question": "What is Newton's second law?",
  "difficulty": "intermediate"
}

Response:
{
  "success": true,
  "answer": "...",
  "topic": "Physics",
  "confidence": 0.95,
  "difficulty": "intermediate",
  "response_time_ms": 123
}
```

## 🎨 Styling Guide

### Color Palette
- **Primary**: #4f46e5 (Indigo)
- **Secondary**: #7c3aed (Violet)
- **Success**: #10b981 (Green)
- **Error**: #ef4444 (Red)
- **Warning**: #f59e0b (Amber)

### Typography
- **Font Family**: Segoe UI, Tahoma, Geneva, Verdana, sans-serif
- **Base Font Size**: 16px
- **Line Height**: 1.6

### Spacing
- **Container Max Width**: 1000px
- **Default Padding**: 20-40px
- **Grid Gap**: 15-20px

## 📱 Responsive Breakpoints

- **Mobile**: < 768px
- **Tablet**: 768px - 1024px
- **Desktop**: > 1024px

## ♿ Accessibility Features

### Implemented
- Semantic HTML structure
- ARIA labels and roles
- Keyboard navigation support
- High contrast mode option
- Font size adjustment (0.8x - 1.5x)
- Reduced motion support
- Color-blind friendly design

### Best Practices
- All buttons have clear labels
- Form inputs are properly labeled
- Links are distinguishable
- Focus indicators are visible
- Screen reader compatible

## 🔒 Security

### Client-Side
- HTML sanitization to prevent XSS
- No sensitive data stored in localStorage
- CORS-enabled for backend communication

### Data Privacy
- Question history stored locally only
- No user tracking by default
- Analytics can be disabled
- No cookies used for tracking

## 🧪 Browser Support

| Browser | Version | Status |
|---------|---------|--------|
| Chrome | Latest | ✅ Supported |
| Firefox | Latest | ✅ Supported |
| Safari | Latest | ✅ Supported |
| Edge | Latest | ✅ Supported |
| IE 11 | - | ❌ Not Supported |

## 📊 Performance

### Optimization Techniques
- Minified CSS and JavaScript
- Efficient DOM manipulation
- Event delegation
- Debounce/Throttle for frequent events
- Local caching of history
- Optimized animations (CSS-only where possible)

### Metrics
- First Contentful Paint: < 1s
- Time to Interactive: < 2s
- Largest Contentful Paint: < 2.5s

## 🐛 Troubleshooting

### Question not being answered
- Check internet connection
- Verify backend server is running
- Try rephrasing the question more specifically
- Check browser console for errors

### History not persisting
- Check if localStorage is enabled
- Clear browser cache and try again
- Check browser privacy settings

### Styling issues
- Clear browser cache (Ctrl+Shift+Delete)
- Check if CSS file is loaded correctly
- Verify CSS variables are supported

### API errors
- Verify backend is running on correct port
- Check CORS settings
- Review network tab in developer tools

## 📞 Support

For issues or feature requests:
1. Check the FAQ page
2. Review the About page
3. Check browser console for error messages
4. Contact the development team

## 📝 License

This project is part of an Engineering Final Year Project.

## 🙏 Contributing

Contributions are welcome! Please follow these guidelines:
- Maintain code quality and style
- Test on multiple browsers
- Update documentation
- Follow accessibility standards

---

**Created with ❤️ for students preparing for competitive exams**
