# Python map(), filter(), any() and all()

# 1. map() - Apply a function to every item

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda number: number ** 2, numbers))

print(squares)

# 2. map() with strings

names = ["luffy", "zoro", "sanji"]

uppercase_names = list(map(str.upper, names))

print(uppercase_names)

# 3. filter() - Select items based on a condition

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = list(filter(lambda number: number % 2 == 0, numbers))

print(even_numbers)

# 4. filter() with strings

names = ["Ram", "Shyam", "Amit", "Alexander"]

long_names = list(filter(lambda name: len(name) > 4, names))

print(long_names)

# 5. any() - Check whether at least one condition is True

marks = [35, 45, 80, 25]

has_failed_student = any(mark < 35 for mark in marks)

print(has_failed_student)

# 6. all() - Check whether every condition is True

marks = [45, 60, 80, 75]

all_students_passed = all(mark >= 35 for mark in marks)

print(all_students_passed)

# 7. Combining map() and filter()

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_squares = list(
    map(
        lambda number: number ** 2,
        filter(lambda number: number % 2 == 0, numbers)
    )
)

print(even_squares)

# 8. Empty iterable behaviour

print(any([]))
print(all([]))