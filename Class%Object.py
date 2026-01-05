# CLASS – BASICS
# class ClassName:
#     variables
#     methods

# OBJECT – BASICS
# object_name = ClassName()

# Basic Class and Object
class Student:
    name = "Sahil"

s = Student()
print(s.name)

# Class with Method
class Student:
    def show(self):
        print("This is a student")

s = Student()
s.show()

# Class with Constructor (__init__)
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s = Student("Sahil", 22)
print(s.name, s.age)

# Multiple Objects of Same Class
class Student:
    def __init__(self, name):
        self.name = name

s1 = Student("Sahil")
s2 = Student("Rahul")

print(s1.name)
print(s2.name)

# Class with Multiple Methods
class Calculator:
    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

c = Calculator()
print(c.add(5, 3))
print(c.sub(5, 3))


# Example 
class Student:
    def __init__(self, name):
        self.name = name         # the right side name is coming from the argument in the init(). While with the left side name we are defining a new property for the object and assigning value to that property with right side name

    def intro(self):
        print('Hi I am', self.name)

    def change_name(self, name):
        self.name = name

john = Student('john')

# access method
john.intro()

# access attribute
print(john.name)

# change name
john.change_name('JJOOHHNN')
john.intro()


# The above code is correct, but we'd like to pass name and age when we create object. 
# So this is how we'll modify the code

class Employee:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    
    def details(self):
        print("Employee Name: ",  self.name)
        print("Employee Age: ", self.age)
 

emp1 = Employee("John", 26)         # creating object named emp1  --> the arguments are passed to init() automatically, and emp1 automatically gets name and age properties as passed
emp2 = Employee("Jane", 24)         # creating object named emp2  --> here also the arguments are passed to inti() without explicit calling

emp1.details()
emp2.details()

