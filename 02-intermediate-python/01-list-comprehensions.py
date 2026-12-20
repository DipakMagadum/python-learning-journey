# Python List Comprehensions
# List comprehension is a concise way to create a new list from an iterable.
# It allows us to apply expressions and conditions in a single line instead of
# writing multiple lines using a traditional for loop.
# 1. Normal way to create a list
numbers = []

for number in range(1, 6):
    numbers.append(number)

print(numbers)


# 2. Using list comprehension
numbers = [number for number in range(1, 6)]

print(numbers)


# 3. Square of numbers
squares = [number ** 2 for number in range(1, 6)]

print(squares)


# 4. Even numbers
even_numbers = [
    number for number in range(1, 11)
    if number % 2 == 0
]

print(even_numbers)


# 5. Odd numbers
odd_numbers = [
    number for number in range(1, 11)
    if number % 2 != 0
]

print(odd_numbers)


# 6. Convert names to uppercase
names = ["luffy", "zoro", "sanji"]

uppercase_names = [name.upper() for name in names]

print(uppercase_names)


# 7. Filter names by length
names = ["Ram", "Shyam", "Amit", "Alexander"]

long_names = [name for name in names if len(name) > 4]

print(long_names)


# 8. If-else inside list comprehension
numbers = [1, 2, 3, 4, 5, 6]

results = [
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]

print(results)