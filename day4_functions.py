def greet():
    print("Hello, welcome to automation learning")

greet()

### Functions with parameters
def greet(name):
    print("Hello", name)

greet("Amina")
greet("Tester")

### Funtions Using Return Values
def add(a, b):
    return a + b

result = add(3, 5)
print("Sum is:", result)


### Functions for practical tester logic
def login_status(is_logged_in):
    if is_logged_in:
        return "User logged in"
    else:
        return "User not logged in"

print(login_status(True))
print(login_status(False))
