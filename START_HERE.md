# 🚀 Multimodal AI Profiling System - Quick Start

## ✅ System Status: OPTIMIZED
All systems are go! The project has been modernized, redundant files removed, and critical API connections fixed.

### 🌟 New Features
- **Real-time System Status**: Dashboard now shows live backend connectivity.
- **Enhanced UI**: refined glassmorphism design and animations.
- **Robust Auth**: Fixed registration and login flows with proper error handling.
- **Clean Architecture**: Legacy Flask code archived, pure FastAPI backend enabled.

---

## 📋 How to Run the Project

### **Option 1: One-Click Start (Recommended)**
Use the all-in-one script to launch both backend and frontend:
```bash
start_app.bat
```
*Allows 10-20 seconds for the backend ML models to load.*

### **Option 2: Manual Start**

#### Terminal 1 - Backend:
```bash
start_backend.bat
```
*Wait until you see "Application startup complete".*

#### Terminal 2 - Frontend:
```bash
start_frontend.bat
```

---

## 🔍 Access Points
- **Frontend UI:** [http://localhost:3000](http://localhost:3000)
- **API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **Database View:** Check `database.html` (legacy) or use Admin Panel.

---

## 🛠️ Troubleshooting

- **System Offline?** Check if `start_backend.bat` window is open. The "System Offline" badge on the dashboard will turn Green automatically when the backend is ready.
- **Login Failed?** Ensure you are using the correct email. Test user: `test@example.com` / `test123`.
- **Port Conflicts?** Run `check_servers.bat` to see if ports 8000 or 3000 are blocked.

---

**Happy Profiling! 🚀**
