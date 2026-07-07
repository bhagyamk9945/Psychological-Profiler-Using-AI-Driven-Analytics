# 🚀 HOW TO RUN THE PROJECT - COMPLETE GUIDE

## 📋 **QUICK START (Every Time You Want to Run)**

### **Method 1: Separate Terminals (Recommended)**

#### **Terminal 1 - Backend:**
```bash
cd "e:\MCA NOTES\AI PROJECT - Copy"
venv\Scripts\activate
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

#### **Terminal 2 - Frontend:**
```bash
cd "e:\MCA NOTES\AI PROJECT - Copy\frontend"
npm start
```

---

### **Method 2: Use Helper Scripts (Easiest)**

#### **Backend:**
```bash
start_backend.bat
```

#### **Frontend:**
```bash
start_frontend.bat
```

---

## 🎯 **COMPLETE STEP-BY-STEP FROM SCRATCH**

### **Step 1: First Time Setup (ONLY ONCE)**

```bash
# Navigate to project
cd "e:\MCA NOTES\AI PROJECT - Copy"

# Create virtual environment (if not exists)
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install backend dependencies
pip install uvicorn fastapi sqlalchemy python-multipart python-jose[cryptography] passlib[bcrypt] pydantic[email] reportlab

# Install frontend dependencies
cd frontend
npm install --legacy-peer-deps
cd ..
```

---

### **Step 2: Every Time You Want to Run**

#### **Open Terminal 1 - Start Backend:**
```bash
cd "e:\MCA NOTES\AI PROJECT - Copy"
venv\Scripts\activate
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

**Keep this terminal open!** You'll see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

#### **Open Terminal 2 - Start Frontend:**
```bash
cd "e:\MCA NOTES\AI PROJECT - Copy\frontend"
npm start
```

**Keep this terminal open!** You'll see:
```
Compiled successfully!
Local: http://localhost:3000
```

Browser will open automatically to http://localhost:3000

---

## 🎨 **EASIEST METHOD - Use Batch Files**

I've created helper scripts for you:

### **Option A: Start Both Together**
```bash
start_fast.bat
```

### **Option B: Start Separately**
```bash
# Terminal 1
start_backend.bat

# Terminal 2
start_frontend.bat
```

---

## 📊 **What You Should See**

### **Backend Terminal:**
```
INFO:     Will watch for changes in these directories: ['E:\\MCA NOTES\\AI PROJECT - Copy']
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [19072] using StatReload
INFO:     Started server process [19073]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### **Frontend Terminal:**
```
Starting the development server...

Compiled successfully!

You can now view multimodal-ai-profiling-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

---

## 🌐 **Access Points**

Once both are running:
- **Frontend (React UI)**: http://localhost:3000
- **Backend API Docs**: http://localhost:8000/docs
- **Backend API**: http://localhost:8000

---

## 🛑 **How to Stop**

Press `Ctrl+C` in each terminal to stop the servers.

---

## 🔧 **Troubleshooting**

### **If Backend Won't Start:**
```bash
pip install uvicorn fastapi sqlalchemy python-multipart python-jose[cryptography] passlib[bcrypt] pydantic[email]
```

### **If Frontend Won't Start:**
```bash
cd frontend
npm install --legacy-peer-deps
```

### **If Port Already in Use:**
```bash
# Kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

---

## 📝 **Daily Workflow**

### **Every Day:**
1. Open 2 terminals
2. Terminal 1: `start_backend.bat`
3. Terminal 2: `start_frontend.bat`
4. Browser opens automatically
5. Login and use the app!

### **When Done:**
- Press `Ctrl+C` in both terminals
- Close terminals

---

## 🎯 **Recommended: Create Desktop Shortcuts**

### **Backend Shortcut:**
- Right-click `start_backend.bat`
- Create shortcut
- Move to desktop

### **Frontend Shortcut:**
- Right-click `start_frontend.bat`
- Create shortcut
- Move to desktop

Then just **double-click both shortcuts** to start!

---

## ✅ **Summary - Simplest Way**

```bash
# Every time you want to run the project:

# 1. Double-click: start_backend.bat
# 2. Double-click: start_frontend.bat
# 3. Browser opens automatically to http://localhost:3000
# 4. Login and use!
```

---

**That's it! Your complete multimodal AI psychological profiling system is ready to use!** 🎉
