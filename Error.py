#29/07/2025
#Exception Handling
#syntax error: like missing colons
"""
x = 5
if x>5
   print("x is greater")
"""

""""""
"""
for i in range(i)
    print(i)
    
"""
""""
# ValueError
l1 = [1, 2, 3, 4]
l1.remove(5)  # 5 not in list
print(l1)

# IndexError
s = "hello"
print(s[6])  # Index out of range

# TypeError
s = "hi"
print(s + 1)  # Can't add string and number

# NameError
print(j)  # j is not defined

# AttributeError
s = "hi"
print(s.uppers())  # Method should be upper()
"""


#Runtime Error: Errors that occur while programm is running

#zeroDivision error

#a = 10
#b = 0
#print(a/b)


# keyError:
#person = {"name": "Alice" , "age" : 24}
#print(person["place"])


#Logical Error:
# Wrong logic for addition
"""
a = 5
b = 5
sum = a * b
print("Sum is:", sum)  # Output: 25 instead of 10

# Voting logic error
age = 17
if age > 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
# Should be age >= 18
"""



#Exception Handling Blocks:


"""
try:	Code that may raise an error
except:	Code to handle specific errors
else:	Executes if no exception occurs in try block
finally:	Always executes (used for cleanup)

"""
#try except 
"""
age = 21
try:
    age = int(input("Enter your age: "))  # user enters a non-numeric value like 'abc'
    print("Your age is:", age)

except ValueError:
    print("Invalid input! Please enter a valid number.")

"""

"""
try:
    colors = ["red", "blue", "green"]
    print(colors[5])  # Index out of range

except IndexError:
    print("That index doesn't exist in the list!")
"""

#Multiple Except 

"""

try:
    num = int(input("Enter a number: "))
    result = 10 / num
    print("Result:", result)

except ValueError:
    print("Invalid input. Please enter a number.")

except ZeroDivisionError:
    print("Can't divide by zero!")

"""


#try-except-else:
"""
a = 0
try:
    result = 10 / a
except ZeroDivisionError:
    print("You can't divide by zero!")
else:
    print("Division successful! Result is:", result)
"""

#try-except-finally

"""

try:
    a = int(input("Enter a number: "))
    print("You entered:", a)

except ValueError:
    print("Invalid input!")

finally:
    print("Execution completed. Cleanup done.")
"""
""""
count = 5
while count > 2
    print("count:", count)
    count-=1
"""
""""
try:
    a = int(input("Enter number: "))
    try:
        b = 10 / a
    except ZeroDivisionError:
        print("Inner: Cannot divide")
except ValueError:
    print("Outer: Invalid number")
"""

"""
#nested try-except blocks:
try:
    a = int(input("give a number:"))
    try:
        b = 10/a
        print(b)
    except ZeroDivisionError:
        print("cant divide number:")
except ValueError:
    print("invalid value:")
    
"""


#raise block:
"""
age = 3
if age > 18:
    print("eligible for vote")
else:
    raise ValueError("invalid input")
"""

#raise block:
""""
x = -1
if x<0:
    raise ValueError("negative not allowed")

"""


#Multiple exceptions
try:
    x = int(input("Enter number: "))
    y = 10 / x
    print("y:", y)
except(ZeroDivisionError, ValueError) as e:
    print("invalid num")
