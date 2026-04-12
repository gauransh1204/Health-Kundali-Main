import sqlite3

# Connect to the database
conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

# Count users
cursor.execute("SELECT COUNT(*) FROM user_profiles")
count = cursor.fetchone()[0]
print(f"Total users: {count}")

# Query the user_profiles table
cursor.execute("SELECT health_id, name, email, contact, dob FROM user_profiles")
rows = cursor.fetchall()

print("User Profiles:")
for row in rows:
    print(row)

conn.close()
