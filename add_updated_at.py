import sqlite3

conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE user_profiles ADD COLUMN updated_at DATETIME")
    print("Added updated_at to user_profiles")
except sqlite3.OperationalError as e:
    print(f"Error: {e}")

conn.commit()
conn.close()
