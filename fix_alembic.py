import sqlite3

conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

cursor.execute("UPDATE alembic_version SET version_num = '1e37d249bebe'")
conn.commit()

cursor.execute("SELECT * FROM alembic_version")
print(cursor.fetchone())

conn.close()
