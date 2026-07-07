"""
Check if users exist in the database and display them
"""

from backend.database import SessionLocal
from backend.models.user import User

db = SessionLocal()

try:
    with open("users_dump.txt", "w", encoding="utf-8") as f:
        print("Checking users...")
        try:
            users = db.query(User).all()

            if not users:
                msg = "No users found in database."
                print(msg)
                f.write(msg)
            else:
                print(f"Found {len(users)} users:")
                f.write(f"Found {len(users)} users:\n")
                for user in users:
                    msg = f"  - Email: {user.email}, Name: {user.name}, Role: {user.role}"
                    print(msg)
                    f.write(msg + "\n")
        except Exception as e:
            if "no such column" in str(e):
                print("\n❌ DATABASE SCHEMA ERROR DETECTED!")
                print("The database is outdated and missing columns (likely 'role').")
                print("Please run: fix_database_error.bat")
                f.write("DATABASE SCHEMA ERROR: Outdated database.")
            else:
                print(f"Error checking users: {e}")
                f.write(f"Error: {e}")

finally:
    db.close()
