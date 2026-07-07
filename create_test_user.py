"""
Create a test user for login
"""

from backend.database import SessionLocal
from backend.models.user import User
from backend.auth.security import get_password_hash

# Test user credentials
TEST_EMAIL = "test@example.com"
TEST_PASSWORD = "test123"
TEST_NAME = "Test User"

db = SessionLocal()

try:
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == TEST_EMAIL).first()
    
    if existing_user:
        print(f"⚠️  User already exists: {TEST_EMAIL}")
        print()
        print("Login credentials:")
        print(f"  Email: {TEST_EMAIL}")
        print(f"  Password: {TEST_PASSWORD}")
    else:
        # Create new user
        new_user = User(
            name=TEST_NAME,
            email=TEST_EMAIL,
            password=get_password_hash(TEST_PASSWORD),
            role="user"
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        print("✅ Test user created successfully!")
        print()
        print("Login credentials:")
        print(f"  Email: {TEST_EMAIL}")
        print(f"  Password: {TEST_PASSWORD}")
        print()
        print("You can now login at: http://localhost:3000/login")
        
except Exception as e:
    print(f"❌ Error creating user: {e}")
    db.rollback()
finally:
    db.close()
