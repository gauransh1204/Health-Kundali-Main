import sqlite3
import sys
import os

# Add the backend path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'Medical-Hub-main', 'BACKEND'))

from app.auth import get_password_hash

# Connect to the database
conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

# Hospital data
name = "City Central Hospital"
email = "cch@gmail.com"
address = "123 Main St, City"
city = "City"
state = "State"
pincode = "123456"
contact = "1234567890"
specialization = "General"
number_of_beds = 100
number_of_doctors = 50
hospital_type = "General"
total_patient_capacity = 200
password = get_password_hash("password123")  # Default password

# Insert hospital
cursor.execute("""
INSERT INTO hospitals (name, email, address, city, state, pincode, contact, specialization, number_of_beds, number_of_doctors, hospital_type, total_patient_capacity, password)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", (name, email, address, city, state, pincode, contact, specialization, number_of_beds, number_of_doctors, hospital_type, total_patient_capacity, password))

conn.commit()
print("Hospital added successfully!")

conn.close()
