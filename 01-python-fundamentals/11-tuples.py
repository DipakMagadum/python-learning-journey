# Python Tuples

# 1. Creating a tuple
fruits = ("Apple", "Mango", "Banana", "Orange")

print(fruits)


# 2. Accessing tuple elements
print(fruits[0])
print(fruits[-1])


# 3. Tuple slicing
print(fruits[0:2])


# 4. Finding tuple length
print(len(fruits))


# 5. Checking an element
print("Mango" in fruits)


# 6. Looping through a tuple
for fruit in fruits:
    print(fruit)


# 7. Tuple with duplicate values
numbers = (10, 20, 10, 30, 20)

print(numbers)


# 8. Tuple methods
print(numbers.count(10))
print(numbers.index(20))


# 9. Tuple with a single element
single_value = (50,)
print(type(single_value))


# 10. Tuple packing and unpacking
student = ("Luffy", 25, "Python")

name, age, course = student

print(name)
print(age)
print(course)