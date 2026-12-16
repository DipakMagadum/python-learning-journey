# Python Modules and Packages

# 1. Importing a built-in module
import math

print(math.sqrt(25))
print(math.pi)


# 2. Importing with an alias
import math as m

print(m.factorial(5))


# 3. Importing a specific function
from math import pow

print(pow(2, 3))


# 4. Importing multiple functions
from math import sqrt, ceil, floor

print(sqrt(36))
print(ceil(4.2))
print(floor(4.8))


# 5. Importing our own module
import calculator

print(calculator.add(10, 5))
print(calculator.subtract(10, 5))
print(calculator.multiply(10, 5))
print(calculator.divide(10, 5))


# 6. Importing a specific function from our module
from calculator import add

print(add(20, 30))