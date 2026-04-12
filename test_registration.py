import requests

# Test hospital registration
url = "http://localhost:8000/api/hospital_register/"
data = {
    "name": "Test Hospital",
    "email": "test8@example.com",
    "address": "123 Test St",
    "city": "Test City",
    "state": "Test State",
    "pincode": "123456",
    "contact": "1234567890",
    "specialization": "General",
    "number_of_beds": 50,
    "number_of_doctors": 10,
    "hospital_type": "Private",
    "total_patient_capacity": 100,
    "password": "testpass123"
}

response = requests.post(url, json=data)
print("Registration response:", response.json())

# Test get hospital
get_url = "http://localhost:8000/api/hospital/test8@example.com"
get_response = requests.get(get_url)
print("Get hospital response:", get_response.json())

# Test update hospital
update_url = "http://localhost:8000/api/hospital/test8@example.com"
update_data = {
    "address": "123 Test St",
    "city": "Test City",
    "number_of_beds": 50,
    "number_of_doctors": 10
}
update_response = requests.put(update_url, json=update_data)
print("Update response:", update_response.json())

# Get updated hospital
get_response2 = requests.get(get_url)
print("Updated hospital:", get_response2.json())
