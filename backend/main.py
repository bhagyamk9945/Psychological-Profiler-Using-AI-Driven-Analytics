from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import os
import sys
import warnings

# Suppress all warnings for cleaner logs
warnings.filterwarnings("ignore")

# --- Path Setup ---
# This file lives at: <project_root>/backend/main.py
# We need <project_root> on sys.path so that:
#   - "backend.*" relative imports work when run as `python -m uvicorn backend.main:app`
#   - "ml_pipeline.*" imports work from the routers
_BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
_PROJECT_ROOT = os.path.dirname(_BACKEND_DIR)
if _PROJECT_ROOT not in sys.path:
    sys.path.insert(0, _PROJECT_ROOT)

# Ensure package-relative imports work when running via uvicorn.
from .database import engine, Base
from .models import user, profile, admin_log
from .routers import auth, analysis, admin, reports

app = FastAPI(
    title="Multimodal AI Psychological Profiling System",
    description="AI-powered psychological profiling using text, voice, face, and behavioral analysis",
    version="1.0.0"
)

@app.on_event("startup")
def on_startup():
    print("[INFO] API Server starting up...")
    try:
        Base.metadata.create_all(bind=engine)
        print("[OK] Database tables verified/created.")
    except Exception as e:
        print(f"[ERROR] Database error: {e}")

# CORS - allow all origins for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files - use absolute path to avoid "directory not found" errors
_STATIC_DIR = os.path.join(_PROJECT_ROOT, "static")
_UPLOADS_DIR = os.path.join(_STATIC_DIR, "uploads")
os.makedirs(_UPLOADS_DIR, exist_ok=True)
app.mount("/static", StaticFiles(directory=_STATIC_DIR), name="static")

# Include routers
app.include_router(auth.router)
app.include_router(analysis.router)
app.include_router(admin.router)
app.include_router(reports.router)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to Multimodal AI Psychological Profiling System",
        "version": "1.0.0",
        "endpoints": {
            "docs": "/docs",
            "auth": "/auth",
            "analysis": "/analyze",
            "admin": "/admin",
            "reports": "/reports"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
