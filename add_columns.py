import sqlite3

conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

columns = [
    'city TEXT',
    'state TEXT',
    'pincode TEXT',
    'license_number TEXT',
    'specialization TEXT',
    'number_of_beds INTEGER',
    'number_of_doctors INTEGER',
    'hospital_type TEXT',
    'total_patient_capacity INTEGER'
]

for col in columns:
    try:
        cursor.execute(f"ALTER TABLE hospitals ADD COLUMN {col}")
        print(f"Added {col}")
    except sqlite3.OperationalError as e:
        print(f"Error adding {col}: {e}")

conn.commit()
conn.close()
