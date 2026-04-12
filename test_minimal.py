import requests

# Test hospital registration with minimal fields
url = "http://localhost:8000/api/hospital_register/"
data = {
    "name": "Minimal Hospital",
    "email": "minimal@example.com",
    "password": "pass123"
}

response = requests.post(url, json=data)
print("Minimal registration response:", response.json())

# Test duplicate
response2 = requests.post(url, json=data)
print("Duplicate registration response:", response2.json())
