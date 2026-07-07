import subprocess
import os
import sys
import time

PROJECT_DIR = r"E:\MCA NOTES\AI PROJECT - Copy"
PYTHON_EXE = os.path.join(PROJECT_DIR, "venv", "Scripts", "python.exe")

env = os.environ.copy()
env["PYTHONPATH"] = os.path.join(PROJECT_DIR, "backend") + os.pathsep + env.get("PYTHONPATH", "")
env["PYTHONUTF8"] = "1"
env["PYTHONIOENCODING"] = "utf-8"

log_file = open("backend_run_test.log", "w", encoding="utf-8")
try:
    cmd = [PYTHON_EXE, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", "8006"]
    process = subprocess.Popen(cmd, cwd=PROJECT_DIR, stdout=log_file, stderr=subprocess.STDOUT, env=env)
    print(f"Spawned backend server with PID: {process.pid}")
    
    # Wait to see if it exits
    time.sleep(6)
    ret = process.poll()
    if ret is not None:
        print(f"Server exited immediately with code {ret}")
    else:
        print("Server is running successfully")
        process.terminate()
except Exception as e:
    print(f"Error: {e}")
finally:
    log_file.close()
