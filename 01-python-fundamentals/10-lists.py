# Python Lists

# 1. Creating a list
fruits = ["Apple", "Mango", "Banana", "Orange"]

print(fruits)


# 2. Accessing list elements
print(fruits[0])
print(fruits[-1])


# 3. Changing list elements
fruits[1] = "Grapes"
print(fruits)


# 4. Adding elements
fruits.append("Watermelon")
print(fruits)

fruits.insert(1, "Pineapple")
print(fruits)


# 5. Removing elements
fruits.remove("Banana")
print(fruits)

fruits.pop()
print(fruits)


# 6. Finding list length
print(len(fruits))


# 7. Checking an element
print("Apple" in fruits)


# 8. Looping through a list
for fruit in fruits:
    print(fruit)


# 9. Sorting a list
numbers = [40, 10, 30, 20]

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)