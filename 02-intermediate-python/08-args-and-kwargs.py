# Python *args and **kwargs


# 1. Normal function with fixed arguments

def add_numbers(a, b):
    return a + b


print(add_numbers(10, 20))


# 2. Using *args

def add_numbers(*args):
    print(args)
    print(type(args))

    total = 0

    for number in args:
        total += number

    return total


print(add_numbers(10, 20, 30))
print(add_numbers(5, 10, 15, 20, 25))


# 3. *args with other parameters

def student_details(name, *subjects):
    print("Student:", name)
    print("Subjects:", subjects)


student_details("Luffy", "Python", "SQL", "Django")


# 4. Using **kwargs

def student_details(**kwargs):
    print(kwargs)
    print(type(kwargs))


student_details(
    name="Luffy",
    age=25,
    course="Python"
)


# 5. Loop through **kwargs

def display_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)


display_details(
    name="Zoro",
    age=24,
    city="Mumbai"
)


# 6. Using *args and **kwargs together

def employee_details(*args, **kwargs):

    print("Positional arguments:")

    for value in args:
        print(value)

    print("Keyword arguments:")

    for key, value in kwargs.items():
        print(key, ":", value)


employee_details(
    "Luffy",
    "Developer",
    age=25,
    company="SBFC"
)


# 7. Unpacking a list using *

numbers = [10, 20, 30]

print(*numbers)


# 8. Unpacking a dictionary using **

student = {
    "name": "Luffy",
    "age": 25
}


def show_student(name, age):
    print("Name:", name)
    print("Age:", age)


show_student(**student)


# 9. Combining normal arguments, *args and **kwargs

def employee(name, *skills, city, **details):

    print("Name:", name)
    print("Skills:", skills)
    print("City:", city)
    print("Other details:", details)


employee(
    "Luffy",
    "Python",
    "Django",
    "SQL",
    city="Mumbai",
    company="ABC",
    experience=1
)