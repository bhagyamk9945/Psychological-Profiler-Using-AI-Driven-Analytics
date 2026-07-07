import sys
import os
_backend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "backend"))
if _backend_path not in sys.path:
    sys.path.insert(0, _backend_path)

try:
    print("Importing fastapi...")
    import fastapi
    print("Importing uvicorn...")
    import uvicorn
    print("Importing pydantic...")
    import pydantic
    print("Importing email_validator...")
    import email_validator
    print("Importing backend.main...")
    import backend.main
    print("SUCCESS: All imports worked.")
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
