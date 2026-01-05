# Create and Print a List
numbers = [1, 2, 3, 4, 5]
print(numbers)

# Access List Elements
colors = ["red", "green", "blue"]
print(colors[0])
print(colors[-1])

# Find Length of List
data = [10, 20, 30, 40]
print(len(data))

# Add Elements to List  "append()"
nums = [1, 2, 3]
nums.append(4)
print(nums)

# Insert Element at Position
nums = [1, 2, 4]
nums.insert(2, 3)
print(nums)

# Remove Element from List  "remove()"
nums = [1, 2, 3, 4]
nums.remove(3)
print(nums)

# Delete Element Using Index
nums = [10, 20, 30]
del nums[1]
print(nums)

# Pop Element
nums = [5, 10, 15]
nums.pop()
print(nums)

# Sort a List
nums = [4, 2, 5, 1, 3]
nums.sort()
print(nums)

# Reverse a List
nums = [1, 2, 3]
nums.reverse()
print(nums)

# Check Element Exists in List
nums = [10, 20, 30]
print(20 in nums)

# Loop Through a List
nums = [1, 2, 3]
for i in nums:
    print(i)

# Sum of List Elements
nums = [1, 2, 3, 4]
print(sum(nums))

# Find Maximum & Minimum
nums = [10, 5, 8, 20]
print(max(nums))
print(min(nums))

# Copy a List
a = [1, 2, 3]
b = a.copy()
print(b)

# Concatenate Two Lists
a = [1, 2]
b = [3, 4]
c = a + b
print(c)

# List Slicing
nums = [10, 20, 30, 40, 50]
print(nums[1:4])

# List Comprehension (Basic)
squares = [x*x for x in range(1, 6)]
print(squares)

# Count Occurrence of Element
nums = [1, 2, 2, 3, 2]
print(nums.count(2))

# Clear Entire List
nums = [1, 2, 3]
nums.clear()
print(nums)


# Reverse a List
nums = [1, 2, 3, 4, 5]
nums.reverse()
print("Reversed list:", nums)

# Find the Largest Element in a List
nums = [10, 25, 7, 40, 15]
largest = max(nums)
print("Largest element:", largest)

# Remove Duplicates from a List
nums = [1, 2, 2, 3, 4, 4, 5]
unique_list = list(set(nums))
print("List after removing duplicates:", unique_list)

# Sum of All Elements in a List
nums = [1, 2, 3, 4, 5]
total = sum(nums)
print("Sum of list elements:", total)

# Sort a List
nums = [5, 2, 8, 1, 3]
nums.sort()
print("Sorted list:", nums)
