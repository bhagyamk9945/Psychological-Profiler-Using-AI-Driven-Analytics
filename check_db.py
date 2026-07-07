import sqlite3
import os

db_path = 'database.db'
if not os.path.exists(db_path):
    print(f"Database {db_path} not found.")
else:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("Columns in 'users' table:")
    cursor.execute("PRAGMA table_info(users)")
    for col in cursor.fetchall():
        print(col)
        
    print("\nTables in database:")
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    for table in cursor.fetchall():
        print(table)
        
    conn.close()
