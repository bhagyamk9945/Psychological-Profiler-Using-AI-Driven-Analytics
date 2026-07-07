# 🚨 LOGIN PROBLEM - QUICK FIX

## The Problem
You're seeing: **"Login failed. Please check your credentials."**

## Why This Happens
❌ **No users exist in the database yet!**

---

## 🎯 FASTEST SOLUTION (30 seconds)

### Step 1: Create a Test User
Double-click this file:
```
create_user.bat
```

### Step 2: Login with These Credentials
- **Email:** test@example.com  
- **Password:** test123

### Step 3: Done! ✅

---

## 🔄 ALTERNATIVE: Register a New Account

1. Go to: http://localhost:3000/register
2. Fill in your details
3. Click "Register"
4. Login with your new account

---

## 📋 What the Scripts Do

### `create_user.bat`
- Creates a test user instantly
- Email: test@example.com
- Password: test123

### `check_users.py`
- Shows all users in database
- Run: `python check_users.py`

---

## ⚠️ Important Notes

1. **Backend must be running** before you login
   - Run: `start_backend.bat`

2. **Frontend must be running** to access the UI
   - Run: `start_frontend.bat`

3. **Database exists** but is empty
   - That's why login fails

---

## 🎬 Complete Workflow

```bash
# 1. Start backend (Terminal 1)
start_backend.bat

# 2. Start frontend (Terminal 2)  
start_frontend.bat

# 3. Create test user (Terminal 3 or double-click)
create_user.bat

# 4. Login at http://localhost:3000/login
#    Email: test@example.com
#    Password: test123
```

---

**That's it! Your login should work now!** 🎉
