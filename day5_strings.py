name = "Amina"
message = "Learning Automation"

print(name)
print(message)
print(type(name))
text = "hello world"

print(text.upper())
print(text.lower())
print(text.capitalize())
print(len(text))
email = "amina@test.com"

print("@" in email)
print(email.startswith("amina"))
print(email.endswith(".com"))

response = "Login successful"

if "success" in response.lower():
    print("Test Passed")
else:
    print("Test Failed")


print("Check for Email Validity")
id_str = input()
def CheckValidEmail(id = id_str):
    if "@" in id and id.endswith(".com"):
        print("Email Id is VALID", id)
    else:
        print("INVALID Email, Valid email should include @ and must end with .com")

CheckValidEmail(id = id_str)

