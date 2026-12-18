# Python File Handling

# 1. Writing to a file
file = open("student.txt", "w")

file.write("Name: Luffy\n")
file.write("Course: Python\n")
file.write("City: Mumbai\n")

file.close()


# 2. Reading a file
file = open("student.txt", "r")

content = file.read()
print(content)

file.close()


# 3. Appending data to a file
file = open("student.txt", "a")

file.write("Age: 25\n")

file.close()


# 4. Reading line by line
file = open("student.txt", "r")

for line in file:
    print(line.strip())

file.close()


# 5. Using with statement
with open("student.txt", "r") as file:
    content = file.read()
    print(content)


# 6. Reading specific number of characters
with open("student.txt", "r") as file:
    content = file.read(10)
    print(content)


# 7. Checking whether a file exists
import os

if os.path.exists("student.txt"):
    print("File exists.")
else:
    print("File does not exist.")


# 8. Deleting a file
# Uncomment these lines only when you want to delete the file.

# if os.path.exists("student.txt"):
#     os.remove("student.txt")
#     print("File deleted.")