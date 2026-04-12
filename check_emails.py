import sqlite3

conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM hospitals")
rows = cursor.fetchall()

print("Hospitals:")
for row in rows:
    print(row)

conn.close()
