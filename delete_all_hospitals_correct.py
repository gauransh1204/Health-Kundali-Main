import sqlite3
import os

# Get the current working directory and construct the correct path to the DB
cwd = os.getcwd()
db_path = os.path.join(cwd, 'Medical-Hub-main', 'medical_hub.db')

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Delete all hospitals
cursor.execute("DELETE FROM hospitals")
deleted_count = cursor.rowcount
conn.commit()

print(f"All hospitals deleted. {deleted_count} rows affected.")

conn.close()
