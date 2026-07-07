"""
Create an admin user
"""
import sys
# Add current directory to path
import os
sys.path.append(os.getcwd())

from backend.database import SessionLocal
from backend.models.user import User
from backend.auth.security import get_password_hash

def create_admin(email, password, name):
    db = SessionLocal()
    try:
        # Check if exists
        user = db.query(User).filter(User.email == email).first()
        if user:
            print(f"User {email} already exists. Updating role to admin.")
            user.role = "admin"
            db.commit()
            print("Updated successfully.")
            return

        hashed = get_password_hash(password)
        new_user = User(
            email=email,
            name=name,
            password=hashed,
            role="admin"
        )
        db.add(new_user)
        db.commit()
        print(f"Admin user {email} created successfully.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    create_admin("admin@example.com", "admin123", "System Admin")
