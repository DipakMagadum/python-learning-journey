 # Conditional statements allow a program to make decision based on conditions.

 # A program doesn't always execute every instruction. Sometimes it needs to choose 
#   what to do depending on the given situation

# Python Conditional Statements

# 1. if statement
age = 20

if age >= 18:
    print("You are eligible to vote.")


# 2. if-else statement
marks = 75

if marks >= 40:
    print("You passed.")
else:
    print("You failed.")


# 3. if-elif-else statement
percentage = 85

if percentage >= 90:
    print("Grade A")
elif percentage >= 75:
    print("Grade B")
elif percentage >= 60:
    print("Grade C")
else:
    print("Grade D")


# 4. Nested if statement
age = 22
has_license = True

if age >= 18:
    if has_license:
        print("You can drive.")
    else:
        print("You need a driving license.")
else:
    print("You are not old enough to drive.")
    
    
    # Practice
    #Q1. Take a number from the user and check whether it is even or odd
    
num = int(input("Enter a number: "))

if num %2 == 0:
    print(f"The Number {num} is an even number")  
else:
    print(f"The Number {num} is an odd number")
    
# WAP program to greet you according to your current time. 
# hints import time , then use time.strftime() function

import time

timestamp = time.strftime("%H")

times = int(timestamp)

if times >=1 and times <=11:
    print("Good Morning")
    
elif times >=12 and times <=16:
    print("Good Afternoon")
    
elif times >=17 and times <=20:
    print("Good Evening")

else:
    print("Good night")
