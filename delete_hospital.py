import sqlite3

conn = sqlite3.connect('Medical-Hub-main/BACKEND/medical_hub.db')
cursor = conn.cursor()

# Delete the hospital with email 'cch@gmail.com'
cursor.execute("DELETE FROM hospitals WHERE email = 'cch@gmail.com'")
conn.commit()

print("Hospital deleted.")

conn.close()
