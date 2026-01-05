x = 10
name = "Sahil"
x = int("10")
y = float(5)
z = str(100)
name = input("Enter name: ")
print("Hello", name)

# Arithmetic = +  -  *  /  %  **  //
# Relational = ==  !=  >  <  >=  <=
# Logical = and  or  not

# Control Statements
# if–elif–else
if x > 0:
    print("Positive")
elif x < 0:
    print("Negative")
else:
    print("Zero")

# Loops
# for loop
for i in range(5):
    print(i)

# while loop
i = 1
while i <= 5:
    print(i)
    i += 1

# Loop Control
break
continue
pass

# Data Structures
# List (Mutable)
marks = [10, 20, 30]
marks.append(40)
marks.remove(20)
print(marks)

# Tuple (Immutable)
t = (1, 2, 3)
print(t[0])

# Set (Unique elements)
s = {1, 2, 3}
s.add(4)
s.remove(2)
print(s)

# Dictionary (Key–Value)
student = {"name": "Sahil", "age": 22}
print(student["name"])

# String Operations
s = "Python"
print(s.upper())
print(s.lower())
print(s.replace("Py", "My"))
print(len(s))

# Functions/
# User-defined Function
def add(a, b):
    return a + b
print(add(5, 3))

# Default Arguments
def greet(name="User"):
    print("Hello", name)

# Lambda Functions
square = lambda x: x*x
print(square(5))

# Built-in Functions
len(), type(), sum(), max(), min(), sorted()

# Modules & Packages
import math
print(math.sqrt(25))
from math import pi

# File Handling
# Write File
f = open("data.txt", "w")
f.write("Hello Python")
f.close()

# Read File
f = open("data.txt", "r")
print(f.read())
f.close()

# Exception Handling
try:
    x = int(input())
except ValueError:
    print("Invalid input")
finally:
    print("Done")

# Object-Oriented Programming (OOP)
# Class & Object
class Student:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(self.name)

s = Student("Sahil")
s.show()

# OOP Concepts
# Encapsulation
# Inheritance
# Polymorphism
# Abstraction

# Inheritance
class A:
    def showA(self):
        print("Class A")

class B(A):
    def showB(self):
        print("Class B")

# Python Collections Module
from collections import Counter

# List Comprehension
squares = [x*x for x in range(5)]

# Virtual Environment (Basics)
python -m venv env
env\Scripts\activate
