t = (10, 20, 30)
print(t)
# Multiple Elements
t = (1, 2, 3, 4)
# Single Element Tuple (Important)
t = (5,)

# Tuple with Different Data Types
t = (1, "Python", 3.5, True)
print(t)

# Access Tuple Elements (Indexing)
t = ("a", "b", "c", "d")
print(t[0])
print(t[-1])

# Tuple Slicing
t = (10, 20, 30, 40, 50)
print(t[1:4])

# Length of Tuple
t = (5, 10, 15)
print(len(t))

# Loop Through a Tuple
t = (1, 2, 3)
for i in t:
    print(i)

# Check Element Exists in Tuple
t = (10, 20, 30)
print(20 in t)

# Tuple is Immutable (Proof)
t = (1, 2, 3)
# t[0] = 10   ❌ Error

# Tuple Packing and Unpacking
t = 10, 20, 30
a, b, c = t
print(a, b, c)

# Tuple Functions
t = (5, 2, 8, 2, 2)

print(max(t))
print(min(t))
print(sum(t))
print(t.count(2))
print(t.index(8))

# Convert List to Tuple
lst = [1, 2, 3]
t = tuple(lst)
print(t)

# Nested Tuple
t = ((1, 2), (3, 4))
print(t[0])

# Concatenate Tuples
t1 = (1, 2)
t2 = (3, 4)
t3 = t1 + t2
print(t3)

# Repeat Tuple
t = (1, 2)
print(t * 3)

