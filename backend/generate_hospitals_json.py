import json
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

hospitals = {}

for i in range(1, 6):
    username = f"hospital_{i}"
    password = f"password{i}"
    hospitals[username] = {
        "password": hash_password(password),
        "hospital_id": i
    }

with open("hospitals.json", "w") as f:
    json.dump(hospitals, f, indent=4)

print("Created hospitals.json with 5 hospitals.")
