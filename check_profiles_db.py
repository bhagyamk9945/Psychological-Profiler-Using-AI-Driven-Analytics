import sqlite3
import os

db_path = 'sql_app_new.db'
if not os.path.exists(db_path):
    print(f"Database {db_path} not found.")
else:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("Columns in 'profiles' table:")
    cursor.execute("PRAGMA table_info(profiles)")
    for col in cursor.fetchall():
        print(col)
    
    conn.close()
