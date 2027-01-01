# Python Generators and yield

# 1. Normal function

def get_numbers():
    return [1, 2, 3, 4, 5]

numbers = get_numbers()

print(numbers)

# 2. Generator function using yield

def generate_numbers():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

result = generate_numbers()

print(result)

# 3. Getting values using next()

result = generate_numbers()

print(next(result))
print(next(result))
print(next(result))

# 4. Using a for loop with a generator

def generate_numbers():
    yield 10
    yield 20
    yield 30
    yield 40

for number in generate_numbers():
    print(number)

# 5. Generator with a loop

def count_numbers(limit):
    for number in range(1, limit + 1):
        yield number

for number in count_numbers(5):
    print(number)

# 6. Generator with calculation

def generate_squares(limit):
    for number in range(1, limit + 1):
        yield number ** 2

for square in generate_squares(5):
    print(square)

# 7. Generator expression

numbers = (number ** 2 for number in range(1, 6))

print(next(numbers))
print(next(numbers))

# 8. Converting a generator into a list

result = generate_squares(5)

print(list(result))

# 9. Generator to read a large file line by line

def read_file_lines(filename):
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            yield line.strip()

# Example usage:
# for line in read_file_lines("student.txt"):
#     print(line)