# Python Lambda Functions

# 1. Normal function

def square(number):
    return number ** 2

print(square(5))

# 2. Lambda function

square = lambda number: number ** 2

print(square(5))

# 3. Lambda with two arguments

add = lambda a, b: a + b

print(add(10, 20))

# 4. Lambda with three arguments

calculate_total = lambda a, b, c: a + b + c

print(calculate_total(10, 20, 30))

# 5. Lambda with condition

check_number = lambda number: "Even" if number % 2 == 0 else "Odd"

print(check_number(10))
print(check_number(7))

# 6. Lambda with map()

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda number: number ** 2, numbers))

print(squares)

# 7. Lambda with filter()

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = list(filter(lambda number: number % 2 == 0, numbers))

print(even_numbers)

# 8. Lambda with sorted()

students = [
    ("Luffy", 85),
    ("Zoro", 95),
    ("Sanji", 75)
]

sorted_students = sorted(
    students,
    key=lambda student: student[1]
)

print(sorted_students)

# 9. Lambda with sorted() in descending order

sorted_students = sorted(
    students,
    key=lambda student: student[1],
    reverse=True
)

print(sorted_students)