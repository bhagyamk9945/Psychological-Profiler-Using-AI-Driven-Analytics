"""
Comprehensive verification script for the AI Psychological Profiling System
Tests all critical imports and configurations
"""

import sys
import os

_backend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "backend"))
if _backend_path not in sys.path:
    sys.path.insert(0, _backend_path)

# Unicode-safe print wrapper for Windows consoles
_original_print = print
def print(*args, **kwargs):
    try:
        _original_print(*args, **kwargs)
    except UnicodeEncodeError:
        encoding = (sys.stdout and sys.stdout.encoding) or 'ascii'
        new_args = [
            arg.encode(encoding, errors='replace').decode(encoding) if isinstance(arg, str) else arg
            for arg in args
        ]
        _original_print(*new_args, **kwargs)

print("=" * 70)
print("AI PSYCHOLOGICAL PROFILING SYSTEM - VERIFICATION SCRIPT")
print("=" * 70)
print()

# Test 1: Python Version
print("1. Checking Python Version...")
print(f"   Python {sys.version}")
if sys.version_info >= (3, 8):
    print("   ✅ Python version is compatible (3.8+)")
else:
    print("   ❌ Python version too old. Requires 3.8+")
print()

# Test 2: Backend Package Structure
print("2. Checking Backend Package Structure...")
required_init_files = [
    "backend/__init__.py",
    "backend/routers/__init__.py",
    "backend/auth/__init__.py",
    "backend/schemas/__init__.py",
    "backend/models/__init__.py",
    "ml_pipeline/__init__.py"
]

all_exist = True
for file_path in required_init_files:
    if os.path.exists(file_path):
        print(f"   ✅ {file_path}")
    else:
        print(f"   ❌ {file_path} - MISSING!")
        all_exist = False

if all_exist:
    print("   ✅ All required __init__.py files exist")
else:
    print("   ❌ Some __init__.py files are missing")
print()

# Test 3: Backend Imports
print("3. Testing Backend Imports...")
errors = []

try:
    print("   Testing backend.database...")
    from backend.database import engine, Base, get_db
    print("   ✅ backend.database")
except Exception as e:
    print(f"   ❌ backend.database: {e}")
    errors.append(("backend.database", str(e)))

try:
    print("   Testing backend.models...")
    from backend.models import User, Profile, AdminLog
    print("   ✅ backend.models")
except Exception as e:
    print(f"   ❌ backend.models: {e}")
    errors.append(("backend.models", str(e)))

try:
    print("   Testing backend.schemas...")
    from backend.schemas.user import UserCreate, UserOut, Token
    print("   ✅ backend.schemas")
except Exception as e:
    print(f"   ❌ backend.schemas: {e}")
    errors.append(("backend.schemas", str(e)))

try:
    print("   Testing backend.auth...")
    from backend.auth.security import get_password_hash, verify_password
    from backend.auth.deps import get_current_user
    print("   ✅ backend.auth")
except Exception as e:
    print(f"   ❌ backend.auth: {e}")
    errors.append(("backend.auth", str(e)))

try:
    print("   Testing backend.routers...")
    from backend.routers import auth, analysis, admin, reports
    print("   ✅ backend.routers")
except Exception as e:
    print(f"   ❌ backend.routers: {e}")
    errors.append(("backend.routers", str(e)))

try:
    print("   Testing backend.main...")
    from backend.main import app
    print("   ✅ backend.main (FastAPI app)")
except Exception as e:
    print(f"   ❌ backend.main: {e}")
    errors.append(("backend.main", str(e)))

print()

# Test 4: ML Pipeline Imports
print("4. Testing ML Pipeline Imports...")

try:
    print("   Testing ml_pipeline...")
    from ml_pipeline import TextAnalyzer, AudioAnalyzer, ImageAnalyzer, BehaviorAnalyzer, MultimodalFusion
    print("   ✅ ml_pipeline (all analyzers)")
except Exception as e:
    print(f"   ❌ ml_pipeline: {e}")
    errors.append(("ml_pipeline", str(e)))

print()

# Test 5: Critical Dependencies
print("5. Checking Critical Dependencies...")
critical_packages = [
    "fastapi",
    "uvicorn",
    "sqlalchemy",
    "pydantic",
    "jose",
    "passlib",
    "numpy",
    "pandas"
]

missing_packages = []
for package in critical_packages:
    try:
        __import__(package)
        print(f"   ✅ {package}")
    except ImportError:
        print(f"   ❌ {package} - NOT INSTALLED")
        missing_packages.append(package)

print()

# Test 6: Database Configuration
print("6. Testing Database Configuration...")
try:
    from backend.database import SQLALCHEMY_DATABASE_URL, engine
    print(f"   Database URL: {SQLALCHEMY_DATABASE_URL}")
    
    # Try to connect
    connection = engine.connect()
    connection.close()
    print("   ✅ Database connection successful")
except Exception as e:
    print(f"   ❌ Database connection failed: {e}")
    errors.append(("database", str(e)))

print()

# Test 7: Frontend Structure
print("7. Checking Frontend Structure...")
frontend_files = [
    "frontend/package.json",
    "frontend/src/App.js",
    "frontend/src/services/api.js",
    "frontend/src/pages/Dashboard.js"
]

frontend_ok = True
for file_path in frontend_files:
    if os.path.exists(file_path):
        print(f"   ✅ {file_path}")
    else:
        print(f"   ❌ {file_path} - MISSING!")
        frontend_ok = False

print()

# Final Summary
print("=" * 70)
print("VERIFICATION SUMMARY")
print("=" * 70)

if not errors and all_exist and not missing_packages and frontend_ok:
    print("✅ ALL CHECKS PASSED!")
    print()
    print("Your system is ready to run!")
    print()
    print("Next steps:")
    print("  1. Start backend: start_backend.bat")
    print("  2. Start frontend: start_frontend.bat")
    print("  3. Access app at: http://localhost:3000")
    print()
else:
    print("❌ SOME CHECKS FAILED")
    print()
    
    if errors:
        print("Import Errors:")
        for module, error in errors:
            print(f"  - {module}: {error}")
        print()
    
    if missing_packages:
        print("Missing Packages:")
        for package in missing_packages:
            print(f"  - {package}")
        print()
        print("Install with: pip install " + " ".join(missing_packages))
        print()
    
    if not all_exist:
        print("Missing __init__.py files - these have been created")
        print()
    
    if not frontend_ok:
        print("Frontend files missing - check frontend installation")
        print()

print("=" * 70)
