/**
 * AI GURU - Utility Functions
 * Helper functions for common operations
 */

// ==========================================
// Storage Utilities
// ==========================================

/**
 * Store data in localStorage with encryption (optional)
 */
const Storage = {
  set(key, value) {
    try {
      localStorage.setItem(`aiGuru_${key}`, JSON.stringify(value));
      return true;
    } catch (e) {
      console.error('Storage error:', e);
      return false;
    }
  },

  get(key, defaultValue = null) {
    try {
      const value = localStorage.getItem(`aiGuru_${key}`);
      return value ? JSON.parse(value) : defaultValue;
    } catch (e) {
      console.error('Storage error:', e);
      return defaultValue;
    }
  },

  remove(key) {
    try {
      localStorage.removeItem(`aiGuru_${key}`);
      return true;
    } catch (e) {
      console.error('Storage error:', e);
      return false;
    }
  },

  clear() {
    try {
      const keys = Object.keys(localStorage);
      keys.forEach((key) => {
        if (key.startsWith('aiGuru_')) {
          localStorage.removeItem(key);
        }
      });
      return true;
    } catch (e) {
      console.error('Storage error:', e);
      return false;
    }
  },
};

// ==========================================
// API Utilities
// ==========================================

/**
 * Make API requests with error handling
 */
const API = {
  async request(endpoint, options = {}) {
    const {
      method = 'GET',
      body = null,
      headers = {},
      timeout = 30000,
    } = options;

    const url = endpoint.startsWith('http')
      ? endpoint
      : `/api${endpoint}`;

    const fetchOptions = {
      method,
      headers: {
        'Content-Type': 'application/json',
        ...headers,
      },
    };

    if (body) {
      fetchOptions.body = JSON.stringify(body);
    }

    try {
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), timeout);

      const response = await fetch(url, {
        ...fetchOptions,
        signal: controller.signal,
      });

      clearTimeout(timeoutId);

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
      }

      return await response.json();
    } catch (error) {
      console.error('API request failed:', error);
      throw error;
    }
  },

  post(endpoint, body, options = {}) {
    return this.request(endpoint, {
      method: 'POST',
      body,
      ...options,
    });
  },

  get(endpoint, options = {}) {
    return this.request(endpoint, {
      method: 'GET',
      ...options,
    });
  },

  put(endpoint, body, options = {}) {
    return this.request(endpoint, {
      method: 'PUT',
      body,
      ...options,
    });
  },

  delete(endpoint, options = {}) {
    return this.request(endpoint, {
      method: 'DELETE',
      ...options,
    });
  },
};

// ==========================================
// Validation Utilities
// ==========================================

/**
 * Input validation functions
 */
const Validation = {
  isEmail(email) {
    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return regex.test(email);
  },

  isMinLength(str, length) {
    return str.trim().length >= length;
  },

  isMaxLength(str, length) {
    return str.trim().length <= length;
  },

  isNotEmpty(str) {
    return str.trim().length > 0;
  },

  isAlphanumeric(str) {
    return /^[a-zA-Z0-9]+$/.test(str);
  },

  isNumber(value) {
    return !isNaN(value) && !isNaN(parseFloat(value));
  },

  validateQuestion(question) {
    const errors = [];

    if (!this.isNotEmpty(question)) {
      errors.push('Question cannot be empty');
    }

    if (!this.isMaxLength(question, 500)) {
      errors.push('Question must be less than 500 characters');
    }

    if (question.length < 5) {
      errors.push('Question must be at least 5 characters');
    }

    return {
      isValid: errors.length === 0,
      errors,
    };
  },
};

// ==========================================
// String Utilities
// ==========================================

/**
 * String manipulation functions
 */
const StringUtils = {
  truncate(str, maxLength, suffix = '...') {
    if (str.length <= maxLength) return str;
    return str.substring(0, maxLength - suffix.length) + suffix;
  },

  capitalize(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
  },

  camelToKebab(str) {
    return str.replace(/([a-z0-9]|(?=[A-Z]))/g, '$1-').toLowerCase();
  },

  kebabToCamel(str) {
    return str.replace(/-([a-z])/g, (g) => g[1].toUpperCase());
  },

  slugify(str) {
    return str
      .toLowerCase()
      .trim()
      .replace(/[^\w\s-]/g, '')
      .replace(/\s+/g, '-')
      .replace(/-+/g, '-');
  },

  removeHtml(str) {
    const div = document.createElement('div');
    div.innerHTML = str;
    return div.textContent || div.innerText || '';
  },

  escapeHtml(str) {
    const map = {
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#039;',
    };
    return str.replace(/[&<>"']/g, (m) => map[m]);
  },
};

// ==========================================
// Time & Date Utilities
// ==========================================

/**
 * Date and time functions
 */
const DateUtils = {
  formatDate(date, format = 'MM/DD/YYYY') {
    if (!(date instanceof Date)) {
      date = new Date(date);
    }

    const map = {
      YYYY: date.getFullYear(),
      MM: String(date.getMonth() + 1).padStart(2, '0'),
      DD: String(date.getDate()).padStart(2, '0'),
      HH: String(date.getHours()).padStart(2, '0'),
      mm: String(date.getMinutes()).padStart(2, '0'),
      ss: String(date.getSeconds()).padStart(2, '0'),
    };

    return format.replace(/YYYY|MM|DD|HH|mm|ss/g, (m) => map[m]);
  },

  getTimeAgo(date) {
    const now = new Date();
    const diff = Math.floor((now - new Date(date)) / 1000);

    if (diff < 60) return 'Just now';
    if (diff < 3600) return `${Math.floor(diff / 60)}m ago`;
    if (diff < 86400) return `${Math.floor(diff / 3600)}h ago`;
    if (diff < 604800) return `${Math.floor(diff / 86400)}d ago`;
    return new Date(date).toLocaleDateString();
  },

  getUTCTimestamp() {
    return new Date().toISOString();
  },
};

// ==========================================
// DOM Utilities
// ==========================================

/**
 * DOM manipulation helpers
 */
const DOM = {
  getId(id) {
    return document.getElementById(id);
  },

  getClass(className) {
    return document.querySelectorAll(`.${className}`);
  },

  getQuery(selector) {
    return document.querySelector(selector);
  },

  getQueryAll(selector) {
    return document.querySelectorAll(selector);
  },

  create(tag, classes = '', html = '') {
    const element = document.createElement(tag);
    if (classes) element.className = classes;
    if (html) element.innerHTML = html;
    return element;
  },

  addClass(element, className) {
    element.classList.add(className);
  },

  removeClass(element, className) {
    element.classList.remove(className);
  },

  toggleClass(element, className) {
    element.classList.toggle(className);
  },

  hasClass(element, className) {
    return element.classList.contains(className);
  },

  setStyles(element, styles) {
    Object.assign(element.style, styles);
  },

  setAttribute(element, attr, value) {
    element.setAttribute(attr, value);
  },

  removeAttribute(element, attr) {
    element.removeAttribute(attr);
  },

  on(element, event, callback) {
    element.addEventListener(event, callback);
  },

  off(element, event, callback) {
    element.removeEventListener(event, callback);
  },

  show(element) {
    element.style.display = 'block';
  },

  hide(element) {
    element.style.display = 'none';
  },

  toggle(element) {
    element.style.display =
      element.style.display === 'none' ? 'block' : 'none';
  },
};

// ==========================================
// Array Utilities
// ==========================================

/**
 * Array manipulation functions
 */
const ArrayUtils = {
  unique(arr) {
    return [...new Set(arr)];
  },

  shuffle(arr) {
    const newArr = [...arr];
    for (let i = newArr.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [newArr[i], newArr[j]] = [newArr[j], newArr[i]];
    }
    return newArr;
  },

  flatten(arr, depth = 1) {
    return arr.reduce((flat, toFlatten) => {
      return flat.concat(
        depth > 1 && Array.isArray(toFlatten)
          ? this.flatten(toFlatten, depth - 1)
          : toFlatten
      );
    }, []);
  },

  chunk(arr, size) {
    const chunks = [];
    for (let i = 0; i < arr.length; i += size) {
      chunks.push(arr.slice(i, i + size));
    }
    return chunks;
  },

  groupBy(arr, key) {
    return arr.reduce((groups, item) => {
      const groupKey = item[key];
      if (!groups[groupKey]) {
        groups[groupKey] = [];
      }
      groups[groupKey].push(item);
      return groups;
    }, {});
  },
};

// ==========================================
// Notification System
// ==========================================

/**
 * Simple notification system
 */
const Notification = {
  show(message, type = 'info', duration = 3000) {
    const container = DOM.getId('notifications') || this._createContainer();
    const notification = DOM.create('div', `notification notification-${type}`, message);

    container.appendChild(notification);

    setTimeout(() => {
      notification.style.opacity = '0';
      setTimeout(() => notification.remove(), 300);
    }, duration);
  },

  success(message, duration = 3000) {
    this.show(message, 'success', duration);
  },

  error(message, duration = 5000) {
    this.show(message, 'error', duration);
  },

  warning(message, duration = 4000) {
    this.show(message, 'warning', duration);
  },

  info(message, duration = 3000) {
    this.show(message, 'info', duration);
  },

  _createContainer() {
    const container = DOM.create('div', 'notifications-container');
    document.body.appendChild(container);
    return container;
  },
};

// ==========================================
// Performance Utilities
// ==========================================

/**
 * Performance monitoring and utilities
 */
const Performance = {
  measure(label, fn) {
    const start = performance.now();
    const result = fn();
    const end = performance.now();
    console.log(`${label}: ${(end - start).toFixed(2)}ms`);
    return result;
  },

  async measureAsync(label, fn) {
    const start = performance.now();
    const result = await fn();
    const end = performance.now();
    console.log(`${label}: ${(end - start).toFixed(2)}ms`);
    return result;
  },

  debounce(fn, delay) {
    let timeoutId;
    return function (...args) {
      clearTimeout(timeoutId);
      timeoutId = setTimeout(() => fn.apply(this, args), delay);
    };
  },

  throttle(fn, limit) {
    let inThrottle;
    return function (...args) {
      if (!inThrottle) {
        fn.apply(this, args);
        inThrottle = true;
        setTimeout(() => (inThrottle = false), limit);
      }
    };
  },
};
