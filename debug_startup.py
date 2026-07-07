import subprocess
import sys
import os
import time

PROJECT_DIR = r"e:\MCA NOTES\AI PROJECT - Copy"
PYTHON_EXE = os.path.join(PROJECT_DIR, "venv", "Scripts", "python.exe")

def run_backend():
    print("Attempting to start backend...")
    log_file = open("backend_test_run.log", "w")
    try:
        # Run uvicorn as a subprocess with PYTHONPATH set so database/models/routers imports work
        cmd = [PYTHON_EXE, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", "8000"]
        env = os.environ.copy()
        backend_dir = os.path.join(PROJECT_DIR, "backend")
        env["PYTHONPATH"] = backend_dir + os.pathsep + env.get("PYTHONPATH", "")
        
        process = subprocess.Popen(cmd, cwd=PROJECT_DIR, stdout=log_file, stderr=subprocess.STDOUT, env=env)
        print(f"Process started with PID: {process.pid}")
        
        # Wait for 10 seconds to see if it stays alive
        time.sleep(10)
        
        if process.poll() is None:
            print("Backend is still running after 10 seconds.")
            # We'll leave it running for now to test connection
        else:
            print(f"Backend crashed with return code: {process.returncode}")
            
    except Exception as e:
        print(f"Error starting backend: {e}")
    finally:
        log_file.close()

if __name__ == "__main__":
    run_backend()
