import sys
import os

# Add the backend folder to sys.path
sys.path.append(os.path.join(os.getcwd(), "backend"))
sys.path.append(os.getcwd())

try:
    print("Importing app...")
    from backend.main import app
    print("App imported successfully!")
    
    import uvicorn
    print("Starting uvicorn...")
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="debug")
except Exception as e:
    print(f"FAILED TO START BACKEND: {e}")
    import traceback
    traceback.print_exc()
