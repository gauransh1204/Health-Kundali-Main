import sqlite3
import os
from datetime import datetime

# Get the current working directory and construct the correct path to the DB
cwd = os.getcwd()
db_path = os.path.join(cwd, 'Medical-Hub-main', 'medical_hub.db')

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Sample hospital data
hospitals = [
    {
        'name': 'City General Hospital',
        'email': 'citygeneral@example.com',
        'address': '123 Main St',
        'city': 'New York',
        'state': 'NY',
        'pincode': '10001',
        'contact': '1234567890',
        'license_number': 'LIC123456',
        'specialization': 'General Medicine',
        'number_of_beds': 200,
        'number_of_doctors': 50,
        'hospital_type': 'Public',
        'total_patient_capacity': 250,
        'password': 'hashed_password_1'  # In real scenario, hash it
    },
    {
        'name': 'Metro Health Center',
        'email': 'metrohealth@example.com',
        'address': '456 Health Ave',
        'city': 'Los Angeles',
        'state': 'CA',
        'pincode': '90210',
        'contact': '0987654321',
        'license_number': 'LIC789012',
        'specialization': 'Cardiology',
        'number_of_beds': 150,
        'number_of_doctors': 30,
        'hospital_type': 'Private',
        'total_patient_capacity': 180,
        'password': 'hashed_password_2'
    },
    {
        'name': 'Rural Clinic',
        'email': 'ruralclinic@example.com',
        'address': '789 Country Rd',
        'city': 'Austin',
        'state': 'TX',
        'pincode': '73301',
        'contact': '1122334455',
        'license_number': 'LIC345678',
        'specialization': 'Family Medicine',
        'number_of_beds': 50,
        'number_of_doctors': 10,
        'hospital_type': 'Private',
        'total_patient_capacity': 60,
        'password': 'hashed_password_3'
    }
]

# Insert hospitals
for hospital in hospitals:
    cursor.execute('''
        INSERT INTO hospitals (name, email, address, city, state, pincode, contact, license_number, specialization, number_of_beds, number_of_doctors, hospital_type, total_patient_capacity, password)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        hospital['name'],
        hospital['email'],
        hospital['address'],
        hospital['city'],
        hospital['state'],
        hospital['pincode'],
        hospital['contact'],
        hospital['license_number'],
        hospital['specialization'],
        hospital['number_of_beds'],
        hospital['number_of_doctors'],
        hospital['hospital_type'],
        hospital['total_patient_capacity'],
        hospital['password']
    ))

conn.commit()
print("Sample hospitals inserted successfully.")

conn.close()
