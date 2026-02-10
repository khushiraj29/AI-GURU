# AI GURU - DEPLOYMENT GUIDE

## Issues Fixed ✓

1. **Duplicate Endpoint Error** - Removed duplicate `/api/quiz/submit` endpoint from line 803 in app.py
2. **PowerShell Syntax Errors** - Fixed string formatting issues in test_all.ps1
3. **Created test_all_working.ps1** - A simplified, fully-working test script

---

## QUICK START: DEPLOY & TEST NOW

### Step 1: Install Dependencies (Windows PowerShell)

```powershell
cd c:\Users\bibij\AI-GURU\backend
pip install flask flask-cors python-dotenv
```

**Expected Output:**
```
Successfully installed flask-3.0.0 flask-cors-4.0.0 python-dotenv-1.0.0
```

### Step 2: Start Flask Server (Terminal 1)

```powershell
cd c:\Users\bibij\AI-GURU\backend
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: off
WARNING: This is a development server. Do not use it in production.
Use a production WSGI server instead.
 * Running on http://127.0.0.1:5000
```

**Keep this terminal open!**

### Step 3: Run Tests (Terminal 2)

```powershell
cd c:\Users\bibij\AI-GURU
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\test_all_working.ps1
```

**Expected Output:**
```
================================================
AI GURU - AUTOMATED TEST SUITE
================================================

Test 1: Checking Flask Server...
[PASS] Flask server is running on port 5000

Test 2: Checking Python modules...
[PASS] All modules loaded successfully

Test 3: Testing User Registration...
[PASS] User registration successful

Test 4: Testing User Login...
[PASS] User login successful

...

TEST SUMMARY
==================================================
Server Status: OK
Registration: PASS
Login: PASS
Topics: OK
Quiz Generation: PASS
Quiz Submission: PASS
Frontend Pages: 3/3 loaded

All critical tests PASSED! System is working.
================================================
```

---

## DEPLOYMENT OPTIONS

### Option 1: Local Development (Current Setup)
- **Use when:** Testing locally on your machine
- **Server:** Flask (development)
- **Port:** 5000
- **How to run:**
  ```powershell
  cd backend
  python app.py
  ```

### Option 2: Production Deployment (Recommended for Live)

#### Method A: Heroku Deployment

**Step 1: Install Heroku CLI**
```powershell
# Download from: https://devcenter.heroku.com/articles/heroku-cli
# Or use chocolatey:
choco install heroku-cli
```

**Step 2: Create Procfile**
```bash
web: gunicorn backend.app:app
```

**Step 3: Create requirements.txt**
```bash
pip freeze > requirements.txt
```

**Step 4: Deploy**
```powershell
heroku login
heroku create ai-guru-app
git push heroku main
```

**Step 5: Verify**
```powershell
heroku open
```

#### Method B: AWS Deployment

**Step 1: Create EC2 Instance**
- Instance type: t2.micro (free tier)
- OS: Ubuntu 22.04 LTS
- Security group: Allow ports 80, 443, 5000

**Step 2: SSH and Setup**
```bash
ssh -i key.pem ubuntu@your-instance-ip
sudo apt-get update
sudo apt-get install python3-pip python3-venv
git clone https://github.com/your-repo/ai-guru.git
cd ai-guru
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

**Step 3: Run with Gunicorn**
```bash
gunicorn --workers 4 --bind 0.0.0.0:5000 backend.app:app
```

**Step 4: Setup Nginx Reverse Proxy**
```bash
sudo apt-get install nginx
sudo systemctl start nginx
# Configure /etc/nginx/sites-available/default to proxy to :5000
```

#### Method C: DigitalOcean Deployment

**Step 1: Create Droplet**
- Size: 512MB RAM
- OS: Ubuntu 22.04
- Region: Closest to you

**Step 2: Setup**
```bash
ssh root@your-droplet-ip
apt-get update
apt-get install python3-pip python3-venv nginx
git clone your-repo
cd ai-guru
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

**Step 3: Create Systemd Service**
Create `/etc/systemd/system/ai-guru.service`:
```ini
[Unit]
Description=AI GURU Flask Application
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/root/ai-guru
ExecStart=/root/ai-guru/venv/bin/gunicorn --workers 4 --bind 127.0.0.1:5000 backend.app:app

[Install]
WantedBy=multi-user.target
```

**Step 4: Enable and Start**
```bash
systemctl enable ai-guru
systemctl start ai-guru
systemctl status ai-guru
```

---

## PRODUCTION CHECKLIST

Before going live, complete these:

- [ ] Set `app.secret_key` to strong random value in production
- [ ] Set `app.config['SESSION_COOKIE_SECURE'] = True` (requires HTTPS)
- [ ] Use `.env` file with environment variables (don't hardcode)
- [ ] Install production WSGI server: `pip install gunicorn`
- [ ] Setup SSL/HTTPS certificate (Let's Encrypt free)
- [ ] Enable database persistence (switch from in-memory to PostgreSQL)
- [ ] Setup error logging and monitoring
- [ ] Configure CORS properly for your domain
- [ ] Add rate limiting to prevent abuse
- [ ] Setup backup strategy
- [ ] Enable security headers

### Production app.py configuration:
```python
import os
from dotenv import load_dotenv

load_dotenv()

# Security settings
app.secret_key = os.getenv('SECRET_KEY', 'change-this-in-production')
app.config['SESSION_COOKIE_SECURE'] = True  # Only send over HTTPS
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# CORS for your domain only
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://yourdomain.com"],
        "methods": ["GET", "POST"],
        "allow_headers": ["Content-Type", "Authorization"]
    }
})

# Enable production mode
if os.getenv('ENVIRONMENT') == 'production':
    app.config['DEBUG'] = False
```

---

## ENVIRONMENT SETUP FOR DEPLOYMENT

Create `.env` file in project root:
```env
# .env file
ENVIRONMENT=production
SECRET_KEY=your-very-long-random-secret-key-here
DATABASE_PATH=database/ai_guru.db
FLASK_ENV=production
FLASK_DEBUG=0
```

**Never commit `.env` to git!**

---

## QUICK DEPLOYMENT SCRIPT

**deploy.sh** (for Linux/Mac):
```bash
#!/bin/bash

# Stop existing server
pkill -f "python app.py"

# Pull latest code
git pull origin main

# Install dependencies
pip install -r requirements.txt

# Start with gunicorn
gunicorn --workers 4 --bind 0.0.0.0:5000 backend.app:app &

echo "Deployment complete! Server running on port 5000"
```

**deploy.ps1** (for Windows):
```powershell
# Stop existing process
Stop-Process -Name python -Force -ErrorAction SilentlyContinue

# Install dependencies
pip install -r requirements.txt

# Start server
$ProcessArgs = @{
    FilePath = 'python'
    ArgumentList = @('backend/app.py')
    NoNewWindow = $false
    PassThru = $true
}

Start-Process @ProcessArgs

Write-Host "Server started on http://localhost:5000"
```

---

## TESTING COMMANDS (Quick Reference)

### 1. Test Local Server
```powershell
.\test_all_working.ps1
```

### 2. Test Single Endpoint (Registration)
```powershell
$body = @{
    username = "testuser"
    email = "test@example.com"
    password = "Test@123456"
    standard = "11"
    subject = "Physics"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:5000/api/auth/register" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

### 3. Test in Browser
- Login: http://localhost:5000/login
- Register: http://localhost:5000/register
- Dashboard: http://localhost:5000/gamified

---

## TROUBLESHOOTING

### Issue: Port 5000 already in use
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

### Issue: Module import errors
```powershell
# Verify modules exist
python -c "from ai_logic.ncert_database import NCERT_DATABASE; print('OK')"

# Install missing packages
pip install flask flask-cors python-dotenv
```

### Issue: CORS errors in browser
- Make sure Flask server is running
- Check browser console (F12 > Console tab)
- Verify API URL is correct (http://localhost:5000)

### Issue: Authentication errors
```powershell
# Check user_auth.py exists
Test-Path backend/user_auth.py

# Verify import in app.py
python -c "from user_auth import user_manager; print('OK')"
```

---

## FILES FIXED

✓ `backend/app.py` - Removed duplicate `/api/quiz/submit` endpoint  
✓ `test_all.ps1` - Fixed PowerShell syntax errors  
✓ `test_all_working.ps1` - Created working test script (NEW)  

---

## NEXT STEPS

1. ✅ Run `.\test_all_working.ps1` to verify everything works
2. ✅ Test in browser: http://localhost:5000/register
3. ✅ Create account and take a quiz
4. Choose deployment option above
5. Deploy to production server
6. Setup custom domain and SSL
7. Monitor and maintain

---

## SUPPORT

If you encounter issues:

1. Check terminal output for error messages
2. Look at browser console (F12 > Console)
3. Verify all dependencies installed: `pip freeze`
4. Restart Flask server
5. Clear browser cache and cookies
6. Check .env file for missing variables

---

**Your deployment is ready! Start with Step 1 above.**
