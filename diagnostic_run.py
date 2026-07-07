import sys
import os
_backend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "backend"))
if _backend_path not in sys.path:
    sys.path.insert(0, _backend_path)

import traceback
import uvicorn

if __name__ == "__main__":
    try:
        print("Starting Uvicorn programmatically...")
        # Import the app to verify it loads
        from backend.main import app
        print("App loaded successfully. Starting server...")
        uvicorn.run(app, host="0.0.0.0", port=8000)
    except Exception as e:
        print("CRITICAL ERROR CAUGHT:")
        print(e)
        traceback.print_exc()
        input("Press Enter to exit...")
