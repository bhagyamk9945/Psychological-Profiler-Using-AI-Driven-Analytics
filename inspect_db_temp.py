import sqlite3
import os

db_path = r"e:\MCA NOTES\AI PROJECT - Copy\sql_app_new.db"

if not os.path.exists(db_path):
    print(f"Error: {db_path} does not exist.")
else:
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Get tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        print("Tables in database:")
        for table in tables:
            print(f"- {table[0]}")
            # Get column info for each table
            cursor.execute(f"PRAGMA table_info({table[0]})")
            columns = cursor.fetchall()
            for col in columns:
                print(f"  {col[1]} ({col[2]})")
            
            # Show row count
            cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
            count = cursor.fetchone()[0]
            print(f"  Total records: {count}")
            print()
            
        conn.close()
    except Exception as e:
        print(f"An error occurred: {e}")
