# Python Sets

# 1. Creating a set
fruits = {"Apple", "Mango", "Banana", "Orange"}

print(fruits)

# 2. Duplicate values are automatically removed
numbers = {10, 20, 10, 30, 20, 40}

print(numbers)

# 3. Adding elements
fruits.add("Grapes")
print(fruits)

# 4. Adding multiple elements
fruits.update(["Pineapple", "Watermelon"])
print(fruits)

# 5. Removing elements
fruits.remove("Mango")
print(fruits)

fruits.discard("Apple")
print(fruits)

# 6. Removing an arbitrary element
fruits.pop()
print(fruits)

# 7. Checking an element
print("Banana" in fruits)

# 8. Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Union
print(a | b)

# Intersection
print(a & b)

# Difference
print(a - b)

# Symmetric Difference
print(a ^ b)

# 9. Looping through a set
for fruit in fruits:
    print(fruit)

# 10. Finding the number of elements
print(len(fruits))