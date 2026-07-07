"""
Force Reset Database
"""
import os
import sys
import time

# Add current directory to path
sys.path.append(os.getcwd())

from backend.database import engine, Base
from backend.models.user import User

DB_FILE = "sql_app.db"

def force_reset():
    print(f"Targeting: {os.path.abspath(DB_FILE)}")
    
    if os.path.exists(DB_FILE):
        print(f"Found existing database {DB_FILE}. Attempting to delete...")
        try:
            os.remove(DB_FILE)
            print("✅ Database file deleted successfully.")
        except PermissionError:
            print("❌ PermissionError: Could not delete database file. It is being used by another process.")
            print("   Please CLOSE any running servers (terminals) and try again.")
            return False
        except Exception as e:
            print(f"❌ Error deleting file: {e}")
            return False
    else:
        print("No existing database file found.")

    print("Creating new database schema...")
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ New schema created.")
        
        # Verify
        from sqlalchemy import inspect
        insp = inspect(engine)
        columns = [c['name'] for c in insp.get_columns('users')]
        print(f"Columns in 'users' table: {columns}")
        
        if 'role' in columns:
            print("✅ VERIFICATION SUCCESS: 'role' column exists.")
            return True
        else:
            print("❌ VERIFICATION FAILED: 'role' column MISSING after reset.")
            return False
            
    except Exception as e:
        print(f"❌ Error creating schema: {e}")
        return False

if __name__ == "__main__":
    success = force_reset()
    if success:
        # Create admin since we wiped it
        print("\nCreating default admin user...")
        from create_admin import create_admin
        create_admin("admin@example.com", "admin123", "System Admin")
