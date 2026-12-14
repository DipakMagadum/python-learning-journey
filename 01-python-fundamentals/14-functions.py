# Python Functions
# A Function is a reusable block of code that performs a specific task whenever it is called

# syntax

# def function_name(parameters):
      # code & statements
# 1. Creating and calling a function

def greet():   # def  is a keyword that is define function and greet()  is function name 
    print("Welcome to Python!")

greet()


# 2. Function with parameters

def greet_user(name):    # here name is a parameter
    print(f"Hello, {name}!")

greet_user("Luffy")


# 3. Function with multiple parameters

def add_numbers(a, b):
    print("Addition:", a + b)

add_numbers(10, 20)


# 4. Function with return statement

def multiply(a, b):
    return a * b

result = multiply(5, 4)
print("Multiplication:", result)


# 5. Default parameters

def welcome(name, course="Python"):
    print(f"Hello {name}, welcome to {course}!")

welcome("Luffy")
welcome("Luffy", "Django")


# 6. Keyword arguments

def student_details(name, age, city):
    print(name, age, city)

student_details(name="Luffy", age=25, city="Mumbai")


# 7. Function returning multiple values

def calculate(a, b):
    total = a + b
    difference = a - b
    return total, difference

total, difference = calculate(20, 10)

print("Total:", total)
print("Difference:", difference)