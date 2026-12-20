# Dictionary and Set Comprehensions


# 1. Normal dictionary creation
numbers = [1, 2, 3, 4, 5]

squares = {}

for number in numbers:
    squares[number] = number ** 2

print(squares)


# 2. Dictionary comprehension
squares = {
    number: number ** 2
    for number in numbers
}

print(squares)


# 3. Dictionary comprehension with condition
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_squares = {
    number: number ** 2
    for number in numbers
    if number % 2 == 0
}

print(even_squares)


# 4. Convert names into uppercase using dictionary comprehension
names = ["luffy", "zoro", "sanji"]

uppercase_names = {
    name: name.upper()
    for name in names
}

print(uppercase_names)


# 5. Set comprehension
numbers = [1, 2, 2, 3, 3, 4, 5, 5]

unique_numbers = {number for number in numbers}

print(unique_numbers)


# 6. Set comprehension with condition
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = {
    number for number in numbers
    if number % 2 == 0
}

print(even_numbers)


# 7. Convert names into uppercase using set comprehension
names = ["luffy", "zoro", "sanji", "luffy"]

uppercase_names = {name.upper() for name in names}

print(uppercase_names)