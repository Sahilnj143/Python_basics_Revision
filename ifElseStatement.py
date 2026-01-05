# if else Statement
# if condition:
#     statement
# else:
#     statement
# Example
num = -5

if num > 0:
    print("Positive number")
else:
    print("Negative number")

# if elif else Statement
# if condition1:
#     statement
# elif condition2:
#     statement
# else:
#     statement

# Example
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

# Nested if Statement
num = 10
if num >= 0:
    if num == 0:
        print("Zero")
    else:
        print("Positive number")
else:
    print("Negative number")
# Example
age = 20
if age >= 18:
    if age >= 65:
        print("Senior Citizen")
    else:
        print("Adult")
    
# Ternary Operator
num = 10
result = "Even" if num % 2 == 0 else "Odd"
print(result)

# Check Even or Odd
num = 7

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Find Largest of Three Number
a = 10
b = 20
c = 15

if a > b and a > c:
    print("a is largest")
elif b > c:
    print("b is largest")
else:
    print("c is largest")

# Day of the Week
day = 3

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
else:
    print("Invalid day")


# Age Verification Example
age = 20

if age >= 18:
    if age >= 21:
        print("Eligible for driving and voting")
    else:
        print("Eligible for voting only")
else:
    print("Not eligible")

# Username and Password Check
username = "admin"
password = "1234"

if username == "admin":
    if password == "1234":
        print("Login successful")
    else:
        print("Wrong password")
else:
    print("Wrong username")
