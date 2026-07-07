# 🚀 QUICK FIX - Getting Started

## You're seeing the OLD Flask app running!

The logs show you're running the **old Flask app** on port 5000. The **new FastAPI + React system** I built runs on ports 8000 (backend) and 3000 (frontend).

---

## ⚡ Quick Solution

### **Option 1: Use Separate Scripts (Fastest)**

**Terminal 1 - Start Backend:**
```bash
start_backend.bat
```

**Terminal 2 - Start Frontend:**
```bash
start_frontend.bat
```

### **Option 2: First Time Setup**

If this is your first time running the new system:

```bash
setup.bat
```

This will install all dependencies (takes 5-10 minutes first time).

Then run:
```bash
start_app.bat
```

### **Option 3: Manual Start**

**Backend:**
```bash
venv\Scripts\activate
uvicorn backend.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm start
```

---

## 🔍 What's Happening

1. **Old System (Flask)** - Running on http://127.0.0.1:5000
   - This is `app.py` from your previous project
   - Still works but is the old version

2. **New System (FastAPI + React)** - Should run on:
   - Backend: http://localhost:8000
   - Frontend: http://localhost:3000

---

## ✅ To Use the NEW System:

1. **Stop the old Flask app** (Ctrl+C in terminal)

2. **Run setup first time:**
   ```bash
   setup.bat
   ```

3. **Then start the new system:**
   ```bash
   start_backend.bat  (Terminal 1)
   start_frontend.bat (Terminal 2)
   ```

4. **Access:**
   - Frontend: http://localhost:3000
   - API Docs: http://localhost:8000/docs

---

## 🐛 Why It's Slow

The `start_app.bat` runs `pip install -r backend/requirements.txt` every time, which:
- Checks all packages
- Downloads missing ones
- Can take 2-5 minutes

**Solution:** Run `setup.bat` once, then use the separate start scripts.

---

## 📝 New Scripts Created

I've created 3 new helper scripts:

1. **`setup.bat`** - Run ONCE to install everything
2. **`start_backend.bat`** - Quick start backend only
3. **`start_frontend.bat`** - Quick start frontend only

---

## 🎯 Recommended Steps

```bash
# Step 1: First time setup (run once)
setup.bat

# Step 2: Start backend (Terminal 1)
start_backend.bat

# Step 3: Start frontend (Terminal 2)  
start_frontend.bat

# Step 4: Open browser
# http://localhost:3000
```

---

## 💡 Quick Test

To verify the new backend is working:

```bash
# Start backend
start_backend.bat

# Open browser to:
http://localhost:8000/docs
```

You should see the Swagger API documentation!

---

**The new system is much more powerful than the old Flask app!** 🚀
