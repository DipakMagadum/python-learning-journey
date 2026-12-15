# Python Scope

# 1. Global Variable

name = "Luffy" # this is a global variable

def display_name():
    print("Inside function:", name)

display_name()

print("Outside function:", name)


# 2. Local Variable

def student_details():
    age = 25    # this is a global variable
    print("Student age:", age)

student_details()

# age cannot be accessed outside the function


# 3. Local and Global Variables with Same Name

course = "Python"

def show_course():
    course = "Django"
    print("Inside function:", course)

show_course()

print("Outside function:", course)


# 4. Using the global Keyword

language = "Python"

def change_language():
    global language
    language = "Java"

change_language()

print("Updated language:", language)