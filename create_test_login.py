import sqlite3
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Connect to database
conn = sqlite3.connect('sql_app_new.db')
cursor = conn.cursor()

# Create test user with known password
email = "test@test.com"
password = "test123"
hashed = pwd_context.hash(password)

# Delete if exists
cursor.execute("DELETE FROM users WHERE email=?", (email,))

# Insert new user
cursor.execute("""
    INSERT INTO users (email, name, password, role)
    VALUES (?, ?, ?, ?)
""", (email, "Test User", hashed, "user"))

conn.commit()
print(f"Created user: {email} / {password}")
print(f"Hash: {hashed[:50]}...")
conn.close()
