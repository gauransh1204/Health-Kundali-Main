import sqlite3

conn = sqlite3.connect('medical_hub.db')
cursor = conn.cursor()

cursor.execute("""
INSERT INTO hospitals (name, email, address, city, state, pincode, contact, specialization, number_of_beds, number_of_doctors, hospital_type, total_patient_capacity, password)
VALUES ('City Central Hospital', 'cch@gmail.com', '123 Main St, City', 'City', 'State', '123456', '1234567890', NULL, 100, 50, 'General', 200, '$pbkdf2-sha256$29000$cY4xBmAsJWQs5ZxzzlnLuQ$KNIzZqkAWgfltRJXXhddtROlaXMU7PsaH29D8GkPPJDo')
""")

conn.commit()
print("Hospital inserted.")

conn.close()
