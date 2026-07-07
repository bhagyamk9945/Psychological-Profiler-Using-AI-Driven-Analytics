import sys
import os
sys.path.append(os.getcwd())

from backend.database import engine
from sqlalchemy import text

def verify_fix():
    try:
        with engine.connect() as conn:
            # Check if column exists by trying to select it
            result = conn.execute(text("SELECT role FROM users LIMIT 1"))
            print("✅ Database verification successful: 'role' column exists.")
            return True
    except Exception as e:
        print(f"❌ Database verification failed: {e}")
        return False

if __name__ == "__main__":
    verify_fix()
