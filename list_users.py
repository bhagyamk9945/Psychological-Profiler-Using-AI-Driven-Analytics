import sqlite3
import os

db_path = 'sql_app_new.db'
if not os.path.exists(db_path):
    print(f"File {db_path} not found")
else:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT email, role FROM users")
        users = cursor.fetchall()
        print("Users in database:")
        for user in users:
            print(user)
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()
