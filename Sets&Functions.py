# Creating a Set
numbers = {10, 20, 30}
print(numbers)
s = set()

# Set with Duplicate Values
s = {1, 2, 2, 3, 3}
print(s)   # duplicates removed

# Add Elements to a Set
s = {1, 2, 3}
s.add(4)
print(s)

# Remove Elements from a Set
s = {1, 2, 3}
s.remove(2)
print(s)
s.discard(5)   # no error if element not found
print(s)

# Loop Through a Set
s = {10, 20, 30}
for i in s:
    print(i)

# Check Element Exists
s = {5, 10, 15}
print(10 in s)

# Set Operations
# Union
a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)
# Intersection
print(a & b)
# Difference    
print(a - b)
# Symmetric Difference
print(a ^ b)

# Set Functions
s = {2, 4, 6}

print(len(s))
print(max(s))
print(min(s))

# Convert List to Set
lst = [1, 2, 2, 3]
s = set(lst)
print(s)


# -------------------------------
# FUNCTIONS
# ----------------------------------

# Creating a Function
def greet():
    print("Hello, Python!")

greet()

# Function with Parameters
def add(a, b):
    print(a + b)

add(5, 3)

# Function with Return Value
def square(n):
    return n * n

result = square(4)
print(result)

# Function with User Input
def multiply(a, b):
    return a * b

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print(multiply(x, y))

# Default Arguments
def greet(name="User"):
    print("Hello", name)

greet()
greet("Sahil")

# Keyword Arguments
def student(name, age):
    print(name, age)

student(age=22, name="Sahil")

# Variable-Length Arguments
# *args
def total(*numbers):
    print(sum(numbers))

total(1, 2, 3, 4)

# **kwargs
def info(**data):
    print(data)

info(name="Sahil", age=22)

# Lambda Function
square = lambda x: x * x
print(square(5))

# Built-in Functions (Examples)
print(len("Python"))
print(max(5, 10, 15))
print(type(100))

# Function Inside Function
def outer():
    def inner():
        print("Inner function")
    inner()

outer()

# Scope of Variables
x = 10   # global

def show():
    x = 5  # local
    print(x)

show()
print(x)

