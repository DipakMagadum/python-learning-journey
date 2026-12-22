# Python enumerate() and zip()


# 1. Normal loop
names = ["Luffy", "Zoro", "Sanji"]

for name in names:
    print(name)


# 2. Loop with index using enumerate()
for index, name in enumerate(names):
    print(index, name)


# 3. Start index from 1
for index, name in enumerate(names, start=1):
    print(index, name)


# 4. Convert enumerate into a list
result = list(enumerate(names, start=1))
print(result)


# 5. Using zip() with two lists
names = ["Luffy", "Zoro", "Sanji"]
roles = ["Captain", "Swordsman", "Cook"]

for name, role in zip(names, roles):
    print(name, "-", role)


# 6. Convert zip into a list
result = list(zip(names, roles))
print(result)


# 7. Using zip() with three lists
names = ["Luffy", "Zoro", "Sanji"]
roles = ["Captain", "Swordsman", "Cook"]
bounties = [3000000000, 1111000000, 1032000000]

for name, role, bounty in zip(names, roles, bounties):
    print(name, role, bounty)


# 8. What happens when list lengths are different?
students = ["Amit", "Rahul", "Priya"]
marks = [85, 90]

for student, mark in zip(students, marks):
    print(student, mark)


# 9. Using strict=True
# Python raises ValueError if the iterable lengths are different.

# for student, mark in zip(students, marks, strict=True):
#     print(student, mark)

