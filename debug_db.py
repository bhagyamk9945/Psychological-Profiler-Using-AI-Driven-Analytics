import os
import sys
sys.path.append(os.getcwd())

from sqlalchemy import inspect
from backend.database import engine, Base
from backend.models.user import User

DB_FILE = "sql_app_new.db"

def debug_setup():
    print("DEBUGGING DB SETUP...")
    
    # Check Model Definition
    print("\n1. Checking User Model Definition in Python memory:")
    model_columns = [c.name for c in User.__table__.columns]
    print(f"   Columns in User model: {model_columns}")
    
    if 'role' not in model_columns:
        print("   ❌ CRITICAL: 'role' is MISSING from the Python User model definition!")
        print("   Checking file content...")
        with open('backend/models/user.py', 'r') as f:
            print(f.read())
        return

    # Reset DB
    if os.path.exists(DB_FILE):
        print(f"\n2. Deleting existing {DB_FILE}...")
        try:
            os.remove(DB_FILE)
            print("   Deleted.")
        except Exception as e:
            print(f"   ❌ Failed to delete: {e}")
            return

    # Create DB
    print("\n3. Creating tables...")
    Base.metadata.create_all(bind=engine)
    print("   Tables created.")

    # Inspect DB
    print("\n4. Inspecting created database file:")
    insp = inspect(engine)
    db_columns = [c['name'] for c in insp.get_columns('users')]
    print(f"   Columns in 'users' table in DB: {db_columns}")

    if 'role' in db_columns:
        print("\n✅ WE ARE GOOD! 'role' column exists.")
    else:
        print("\n❌ STILL FAILING! DB created without 'role' column.")

if __name__ == "__main__":
    debug_setup()
