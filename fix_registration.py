"""
Fix registration issues by deleting a stuck user
"""
import sys
# Add current directory to path to ensure backend imports work
import os
sys.path.append(os.getcwd())

from backend.database import SessionLocal
from backend.models.user import User

def delete_user(email):
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == email).first()
        if user:
            print(f"Deleting user: {user.email}")
            db.delete(user)
            db.commit()
            print("User deleted successfully.")
        else:
            print(f"User {email} not found.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        email = sys.argv[1]
        delete_user(email)
    else:
        # Default fix for the reported issue
        delete_user("john@gmail.com")
