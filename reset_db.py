#!/usr/bin/env python3
"""
reset_db.py

Safely reset the SQLite database used by the backend.

Behavior:
- Confirms with the user before taking destructive action.
- Backs up the existing sqlite file to `db_backups/` with a timestamp.
- Removes the original sqlite file.
- Recreates the database schema using SQLAlchemy `Base.metadata.create_all`.

Usage:
    python reset_db.py

Type `YES` (all-caps) to confirm the deletion when prompted.
"""
import os
import shutil
import datetime
import sys

try:
    from backend.database import SQLALCHEMY_DATABASE_URL, engine, Base
except Exception as e:
    print("Failed to import backend.database. Run this script from the project root where the backend package is available.")
    print("Error:", e)
    sys.exit(1)


def confirm(prompt: str) -> bool:
    resp = input(prompt).strip()
    return resp == "YES"


def main():
    if not SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
        print("This reset script only supports SQLite databases defined with 'sqlite:///'.")
        print(f"Current SQLALCHEMY_DATABASE_URL: {SQLALCHEMY_DATABASE_URL}")
        return

    # Get filesystem path for sqlite DB file
    db_path = SQLALCHEMY_DATABASE_URL.replace("sqlite:///,", "sqlite:///")
    db_path = db_path.replace("sqlite:///", "", 1)
    db_path = os.path.abspath(db_path)

    print(f"SQLite DB file: {db_path}")

    if not os.path.exists(db_path):
        print("No sqlite DB file found. Creating empty database schema now.")
        Base.metadata.create_all(bind=engine)
        print("Created empty database.")
        return

    print("WARNING: This will backup and then DELETE the existing sqlite database file.")
    print("A backup copy will be created under a 'db_backups' folder next to the DB file.")
    if not confirm("Type YES to proceed: "):
        print("Aborted by user. No changes made.")
        return

    backups_dir = os.path.join(os.path.dirname(db_path), "db_backups")
    os.makedirs(backups_dir, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(backups_dir, f"sql_app_{ts}.db")

    shutil.copy2(db_path, backup_path)
    print(f"Backed up database to: {backup_path}")

    try:
        os.remove(db_path)
        print(f"Deleted original database file: {db_path}")
    except Exception as e:
        print(f"Failed to delete database file: {e}")
        print("Backup exists at:", backup_path)
        return

    # Recreate schema
    Base.metadata.create_all(bind=engine)
    print("Recreated empty database schema.")


if __name__ == "__main__":
    main()
