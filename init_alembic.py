import sqlite3

conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS alembic_version (version_num VARCHAR(32) NOT NULL)")
cursor.execute("INSERT INTO alembic_version (version_num) VALUES ('1e37d249bebe')")
conn.commit()

cursor.execute("SELECT * FROM alembic_version")
print(cursor.fetchone())

conn.close()
