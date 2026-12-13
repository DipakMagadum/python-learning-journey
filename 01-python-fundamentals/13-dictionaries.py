# Python Dictionaries

# 1. Creating a dictionary
student = {
    "name": "Luffy",
    "age": 25,
    "course": "Python",
    "city": "Mumbai"
}

print(student)

# 2. Accessing dictionary values
print(student["name"])
print(student["age"])

# Using get()
print(student.get("course"))

# 3. Adding a new key-value pair
student["email"] = "luffy@example.com"
print(student)

# 4. Updating an existing value
student["age"] = 26
print(student)

# 5. Removing elements
student.pop("city")
print(student)

# Removing the last inserted key-value pair
student.popitem()
print(student)

# 6. Checking whether a key exists
print("name" in student)

# 7. Getting all keys
print(student.keys())

# 8. Getting all values
print(student.values())

# 9. Getting all key-value pairs
print(student.items())

# 10. Looping through a dictionary
for key, value in student.items():
    print(key, ":", value)

# 11. Dictionary length
print(len(student))