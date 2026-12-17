# Python Exception Handling

# 1. Basic try-except

try:
    number = int(input("Enter a number: "))
    print("Number:", number)

except ValueError:
    print("Please enter a valid number.")


# 2. Handling multiple exceptions

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b
    print("Result:", result)

except ValueError:
    print("Please enter numbers only.")

except ZeroDivisionError:
    print("You cannot divide by zero.")


# 3. Using else

try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input.")

else:
    print("You entered:", number)


# 4. Using finally

try:
    file = open("sample.txt", "r")
    print(file.read())

except FileNotFoundError:
    print("File does not exist.")

finally:
    print("Program execution completed.")


# 5. Raising an exception

age = -5

if age < 0:
    raise ValueError("Age cannot be negative.")

print("Age:", age)