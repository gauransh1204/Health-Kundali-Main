import sqlite3

conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS alembic_version")
conn.commit()

print("Dropped alembic_version")

conn.close()
