import sys
import os
_backend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "backend"))
if _backend_path not in sys.path:
    sys.path.insert(0, _backend_path)

try:
    import fastapi
    print("FastAPI: OK")
except ImportError:
    print("FastAPI: MISSING")

try:
    import sqlalchemy
    print("SQLAlchemy: OK")
except ImportError:
    print("SQLAlchemy: MISSING")

try:
    import uvicorn
    print("Uvicorn: OK")
except ImportError:
    print("Uvicorn: MISSING")

try:
    import backend.main
    print("Backend Module: OK")
except ImportError as e:
    print(f"Backend Module: FAILED ({e})")
except Exception as e:
    print(f"Backend Module: FAILED ({e})")
