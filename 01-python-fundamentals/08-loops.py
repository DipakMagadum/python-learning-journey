# loop 
# A loop is used to execute a block of code repeatedly unitl a
# sequence ends or a specifed condition is met 

# python provides two main loops 
#1.for loop
#2.while loop

#1.for loop 
# A for loop is used to iterate over a sequence or iterable and execute
# code for each item

# syntax
# for variable in sequence:
      # code to execute
      
#example print 1 to 10 numbers using for loop
print("example of for loop")
for number in range(1,11):
    print(number)

print("\n" +"-" *40)    
# here, 
# for => starts the loop
# number => stores the current item during each iteration
# in => takes items from the sequence one by one 
# range(1,11) => genrates numbers from 1 to 10   The ending value 11 is not included

# range(start, stop, step)

# print even numbers in 1 to 10 using for loop

for even_numbers in range(1,11):
    if(even_numbers %2 == 0):
        print(even_numbers)
else:
    pass
print("\n" + "-" *40)

#2.while loop
# A while loop execute a block of code repeatedly
# as long as it's condition is True

# syntax
# while condition:
       # code to execute
 
 # print 1 to 5 numbers using while loop
print("example of while loop")
count = 1
 
while count <=5:
     print(count)
     count +=1       # means count = count + 1

print("\n"+ "-" *40) 
# If you forget to update the variable, the loop may never stop. This is called an infinite loop


# break statement
# The break statement immediately stops the loop

print("Example of break statement")

for num in range(1,6):
    if num == 3: 
        break # stop the loop when the num is equal to 3 and stop checking further attempts 
    print(num)

print("\n" + "-" *40)

# continue statement 
# The continue statement skips the current iteration and moves to the next iteration

print("Example of continue statement")

for num1 in range(1,6):
    if num1 == 3:
        continue # continue does not stop the loop.It skips only the current iteration
    print(num1)

print("\n"+ "-" *40)



# pass statement 
# pass is a placeholder statement. It does nothing when executed
# It is used when you want to keep a block of code empty temporarily without getting a syntax error

print("Example of pass statement")
for number in range(1, 6):
    if number == 3:
        pass  #does not skip an iteration or stop a loop

    print(number)

print("\n" + "-"*40)
# When number becomes 3, Python executes pass. Nothing happens, and the program continues to print(number)

# Nested loop
# nested loop is a loop inside a loop konwon as nested loop

# for outer_variable in outer_iterable:
    # This is the outer loop

    # for inner_variable in inner_iterable:
        # This is the inner loop

        # Code to execute
                
for i in range(1,3):
    for j in range(1,4):
        print(i,j,)

# How it works:

# When the outer loop starts executing, it takes the first value from its range, which is 1.

# At this point, the inner loop starts executing.

# The inner loop executes completely, iterating through all its values (1, 2, 3).

# Once the inner loop finishes its execution, the outer loop moves to its next iteration and takes the next value, which is 2.

# Again, the inner loop executes completely.

# Important: Every time the outer loop runs one iteration, the inner loop executes completely.