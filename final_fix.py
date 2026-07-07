import os
import sys

# Ensure we are in the right directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.getcwd())

print("STARTING FINAL FIX...")

# 1. Import Database Config
from backend.database import engine, Base, SessionLocal, SQLALCHEMY_DATABASE_URL

print(f"Target Database URL: {SQLALCHEMY_DATABASE_URL}")

# Extract filename
if "sqlite" in SQLALCHEMY_DATABASE_URL:
    db_file = SQLALCHEMY_DATABASE_URL.replace("sqlite:///./", "").replace("sqlite:///", "")
    db_file_path = os.path.abspath(db_file)
    print(f"Target DB File: {db_file_path}")

    # 2. Delete existing DB
    if os.path.exists(db_file_path):
        print("Existing DB found. Deleting...")
        try:
            os.remove(db_file_path)
            print("✅ Deleted old database file.")
        except Exception as e:
            print(f"❌ Failed to delete DB file: {e}")
            # Try to continue? No, if we can't delete, we can't fix schema blindly unless we use migration.
            # But let's assume renaming worked before.
    else:
        print("No existing DB file. Creating fresh.")

# 3. Import Models
print("Importing User model...")
from backend.models.user import User
# print columns to be sure
print(f"User columns in code: {[c.name for c in User.__table__.columns]}")

# 4. Create Tables
print("Creating tables...")
Base.metadata.create_all(bind=engine)
print("✅ Tables created.")

# 5. Create Admin
print("Creating Admin user...")
from backend.auth.security import get_password_hash

db = SessionLocal()
try:
    admin_email = "admin@example.com"
    existing = db.query(User).filter(User.email == admin_email).first()
    if existing:
        print("Admin already exists (unexpected for fresh DB).")
    else:
        user = User(
            email=admin_email,
            name="System Admin",
            password=get_password_hash("admin123"),
            role="admin"
        )
        db.add(user)
        db.commit()
        print("✅ Admin user created: admin@example.com / admin123")

    # 6. Verify
    print("Verifying...")
    # This query forces the use of 'role' column
    u = db.query(User).filter(User.role == "admin").first()
    if u:
        print(f"✅ VERIFICATION PASSED. Found admin with role: {u.role}")
        with open("fix_status.txt", "w") as f:
            f.write("SUCCESS")
    else:
        print("❌ VERIFICATION FAILED. User not found (role column issue?).")

except Exception as e:
    print(f"❌ ERROR: {e}")
    import traceback
    traceback.print_exc()

finally:
    db.close()
