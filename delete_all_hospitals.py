import sqlite3

conn = sqlite3.connect('Medical-Hub-main/BACKEND/medical_hub.db')
cursor = conn.cursor()

# Delete all hospitals
cursor.execute("DELETE FROM hospitals")
conn.commit()

print("All hospitals deleted.")

conn.close()
