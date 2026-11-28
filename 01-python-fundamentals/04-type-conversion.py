# Type Conversion 
# Type Conversion means converting a value from one data type into another

#there are two type
#1. Implicit conversion => python automatically converts a value when needed
#2. Explicit conversion => We manually convert a value using functions like int() and float()

#Examples

#1. String to Integer

age = "25"  # here "25" is in double quotes  so it consider as a string even its number
age = int(age) # here this int() function/method convert the string to int 

print(age, type(age))

# we can not convert invalid strings like "10.5", "12Dipak" & "Dipak" into integers it will give us error

# num ="10.8"
# num = int(num)
# print(num, type(num))

#2. Integer to float

price = 500
price = float(price)

print(price, type(price))

#3. String to float 

fees = "45000.50"
fees = float(fees)
print(fees, type(fees))
