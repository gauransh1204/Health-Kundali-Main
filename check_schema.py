import sqlite3

conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(hospitals)")
rows = cursor.fetchall()
print("Hospitals table schema:")
for row in rows:
    print(row)

cursor.execute("PRAGMA table_info(user_profiles)")
rows = cursor.fetchall()
print("\nUser profiles table schema:")
for row in rows:
    print(row)

conn.close()
