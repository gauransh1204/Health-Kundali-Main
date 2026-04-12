import sqlite3

# Connect to the database
conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

# Add new columns to hospitals table
try:
    cursor.execute("ALTER TABLE hospitals ADD COLUMN emergency_contact TEXT")
    print("Added emergency_contact column")
except sqlite3.OperationalError as e:
    print(f"Column emergency_contact already exists or error: {e}")

try:
    cursor.execute("ALTER TABLE hospitals ADD COLUMN website TEXT")
    print("Added website column")
except sqlite3.OperationalError as e:
    print(f"Column website already exists or error: {e}")

try:
    cursor.execute("ALTER TABLE hospitals ADD COLUMN established_year INTEGER")
    print("Added established_year column")
except sqlite3.OperationalError as e:
    print(f"Column established_year already exists or error: {e}")

# Commit the changes
conn.commit()

# Check the schema
cursor.execute("PRAGMA table_info(hospitals)")
columns = cursor.fetchall()
print("Hospitals table schema:")
for col in columns:
    print(col)

# Close the connection
conn.close()
