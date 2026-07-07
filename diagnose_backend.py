import os
import sys
_backend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "backend"))
if _backend_path not in sys.path:
    sys.path.insert(0, _backend_path)

try:
    print("Checking imports...")
    import fastapi
    print("fastapi OK")
    import sqlalchemy
    print("sqlalchemy OK")
    import pydantic
    print("pydantic OK")
    import uvicorn
    print("uvicorn OK")
    import multipart
    print("multipart OK")
    
    print("\nChecking backend modules...")
    import backend.main
    print("backend.main OK")
    print("All backend imports successful!")
except Exception as e:
    import traceback
    traceback.print_exc()
