import sqlite3

# Connect to the database
conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

# Count hospitals
cursor.execute("SELECT COUNT(*) FROM hospitals")
count = cursor.fetchone()[0]
print(f"Total hospitals: {count}")

# Query the hospitals table
cursor.execute("SELECT id, name, email, contact FROM hospitals")
rows = cursor.fetchall()

print("Hospitals:")
for row in rows:
    print(row)

conn.close()
