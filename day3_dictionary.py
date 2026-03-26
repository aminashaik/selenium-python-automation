id="d2"
person = {
    "name": "Amina",
    "role": "SDET",
    "experience": 3.5
}

print(person)
print(person["name"])
print(person["role"])
id="d3"
person["company"] = "GenZCorp"
person["experience"] = 4  # update value

print(person)
id="d4"
for key, value in person.items():
    print(key, ":", value)
id="d5"
user = {
    "username": "amina123",
    "password": "secure123",
    "is_logged_in": True
}

if user["is_logged_in"]:
    print("User is logged in")
else:
    print("User is not logged in")
