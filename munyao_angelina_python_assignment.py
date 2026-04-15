# lastname_firstname_python_assignment.py

# =========================
# TASK 1 — Basic Syntax & Variables
# =========================

# Integer
age = 20
print("Integer value (age):", age)

# Float
height = 5.6
print("Float value (height):", height)

# Boolean
is_student = True
print("Boolean value (is_student):", is_student)

# String
name = "Star"
print("String value (name):", name)

# List
fruits = ["apple", "banana", "orange"]
print("List value (fruits):", fruits)


# =========================
# TASK 2 — Data Types Manipulation
# =========================

# Create list
items = ["pen", "book", "phone", "bag", "bottle"]
print("Original list:", items)

# Add new item
items.append("laptop")
print("After adding item:", items)

# Remove one item
items.remove("book")
print("After removing item:", items)

# Access third item (index 2)
print("Third item:", items[2])

# Convert number to string
number = 100
number_str = str(number)
print("Converted number to string:", number_str)


# =========================
# TASK 3 — Control Flow
# =========================

age_input = int(input("Enter your age: "))

if age_input < 18:
    print("Minor")
elif age_input <= 35:
    print("Youth")
else:
    print("Adult")


# =========================
# TASK 4 — Loops
# =========================

# For loop (1 to 10)
print("For loop:")
for i in range(1, 11):
    print(i)

# While loop (10 to 1)
print("While loop:")
count = 10
while count >= 1:
    print(count)
    count -= 1


# =========================
# TASK 5 — Functions
# =========================

def calculate_area(radius):
    area = 3.14 * radius * radius
    return area

# Call function three times
print("Area 1:", calculate_area(2))
print("Area 2:", calculate_area(4))
print("Area 3:", calculate_area(6))


# =========================
# TASK 6 — Object-Oriented Programming
# =========================

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Car: {self.brand}, {self.model}, {self.year}")

# Create two objects
car1 = Car("Toyota", "Corolla", 2020)
car2 = Car("Honda", "Civic", 2022)

# Call method
car1.display_info()
car2.display_info()


# =========================
# TASK 7 — Mini Application (Login)
# =========================

# Stored credentials
stored_username = "admin"
stored_password = "1234"

# User input
username = input("Enter username: ")
password = input("Enter password: ")

# Check login
if username == stored_username and password == stored_password:
    print("Login Successful")
else:
    print("Login Failed")