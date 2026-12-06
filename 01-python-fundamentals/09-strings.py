# String in python
# A string is a sequence of characters used to store text in Python.
# Strings are immutable, which means we cannot directly modify their individual characters after creating them.
# If we want to change a string, we create a new strin

# Python Strings

# 1. Creating strings
name = "Luffy"
language = 'Python'

print(name)
print(language)


# 2. String length
print(len(name))


# 3. String indexing
print(name[0])
print(name[-1])


# 4. String slicing
print(name[0:3])
print(name[1:4])


# 5. String methods
message = "  hello python  "

print(message.upper())
print(message.lower())
print(message.strip())
print(message.replace("python", "world"))
print(message.title())


# 6. String concatenation
first_name = "Monkey"
last_name = "Luffy"

full_name = first_name + " " + last_name
print(full_name)


# 7. String formatting
age = 25

print(f"My name is {name} and I am {age} years old.")