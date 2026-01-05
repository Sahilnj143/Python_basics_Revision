# FOR LOOP
# for variable in sequence:
#     statements

# print numbers from 1 to 5
for i in range(1, 6):
    print(i)

# Print elements of a list
nums = [10, 20, 30]

for n in nums:
    print(n)

# Print characters of a string
name = "Python"

for ch in name:
    print(ch)

# Sum of first 5 numbers
total = 0

for i in range(1, 6):
    total += i

print("Sum =", total)

# Print even numbers
for i in range(2, 11, 2):
    print(i)

# WHILE LOOP
# while condition:
#     statements

# Print numbers from 1 to 5
i = 1

while i <= 5:
    print(i)
    i += 1

# Print even numbers
i = 2

while i <= 10:
    print(i)
    i += 2

# Sum of first 5 numbers
i = 1
total = 0

while i <= 5:
    total += i
    i += 1

print("Sum =", total)

# Countdown
i = 5

while i > 0:
    print(i)
    i -= 1

# User input loop
num = int(input("Enter number: "))
while num > 0:
    print("You entered:", num)
    num = int(input("Enter number: "))

# Prints a pattern using astrisk symbol
rows = int(input("Enter the rows  :"))    # e.g. 3
for i in range(0, rows+1):               # Outer loop will print number of rows   (+1 because range excludes the second number)
    for j in range(i):                   # Inner loop will print number of Astrisk  
        print("*", end='')               # print() can take different arguments, by default end='\n' i.e. new line
    print()   

# NESTED loop
for i in range(4): # outer loop
    for j in range(20, 24): # inner loop
        print(i, j)

# This gives multiplication table of number n given by user input
num = int(input("Enter the number "))  
for i in range(1,11):  
    c = num * i  
    print(f"{num} x {i} ====> {c}") 

# If letter is 'c' then say 'Found letter' else print the letter
letters = ['a', 'b', 'c', 'd', 'e']
for letter in letters:
    if letter == 'c':
        print('Found letter')
        break
    else:
        print(letter)