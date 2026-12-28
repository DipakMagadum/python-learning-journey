# Python Iterables and Iterators


# 1. Iterable example: List

numbers = [10, 20, 30, 40]

for number in numbers:
    print(number)


# 2. Creating an iterator using iter()

numbers = [10, 20, 30]

number_iterator = iter(numbers)

print(next(number_iterator))
print(next(number_iterator))
print(next(number_iterator))


# 3. StopIteration example

numbers = [10, 20]

number_iterator = iter(numbers)

print(next(number_iterator))
print(next(number_iterator))

# The next call raises StopIteration because
# there are no more values.
# print(next(number_iterator))


# 4. Using a while loop with an iterator

numbers = [100, 200, 300]

number_iterator = iter(numbers)

while True:
    try:
        number = next(number_iterator)
        print(number)

    except StopIteration:
        break


# 5. String is also an iterable

name = "Luffy"

name_iterator = iter(name)

print(next(name_iterator))
print(next(name_iterator))
print(next(name_iterator))


# 6. Dictionary is also an iterable

student = {
    "name": "Luffy",
    "age": 25,
    "course": "Python"
}

student_iterator = iter(student)

print(next(student_iterator))


# 7. Iterating over dictionary items

student_iterator = iter(student.items())

print(next(student_iterator))
print(next(student_iterator))


# 8. Checking whether an object is iterable

from collections.abc import Iterable, Iterator

numbers = [10, 20, 30]
number_iterator = iter(numbers)

print(isinstance(numbers, Iterable))
print(isinstance(numbers, Iterator))

print(isinstance(number_iterator, Iterable))
print(isinstance(number_iterator, Iterator))