#29/07/2025
#Exception Handling
#syntax error:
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
try:
    result = 10 / 2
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
while count > 2:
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

# def multiply(a,b):
#     return a+b

# x = None
# if x:                         # None is False → condition fails
#     print("Not None")
# else:                         # Runs since condition failed
#     print("It is None")   


# for i in range(2):             # Outer loop (runs 2 times)
#     for j in range(3):         # Inner loop (runs 3 times for each i)
#         print(i*j) 
        
# # Multiplication table of 2
# for i in range(1, 11):     # Loop from 1 to 10
#     print("2 x", i, "=", 2 * i)
    

# # Full multiplication tables (1 to 10)
# for i in range(1, 11):          # Number whose table we want
#     for j in range(1, 11):      # Multiplier
#         print(i, "x", j, "=", i * j)
    

# def add(a,b):
#     return a+b
# result = add(2,3)
# print(result)

# def add_print(a, b):
#     print(a + b)                 # Only prints value
# add_print(2, 3)



# x = 10                           # Global variable

# def fun():
#     global x                     # Use global variable inside function
#     #x = 20                       # Modify global x
#     y = 30                       # Local variable
#     print("Inside:", x, y)

# fun()                            # Inside: 20 30
# print("Outside:", x)



# # #4. Leap Year Check
# # year = int(input("Enter year: "))

# # # Leap year rules:
# # # divisible by 4 and not divisible by 100 OR divisible by 400
# # if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
# #     print("Leap Year")
# # else:
# #     print("Not a Leap Year")
    
    
# # word = "kavyasaketh".lower()
# # for ch in word:
# #     if ch in "aeiou":
# #         print("vowel")
# #     else:
# #         print("consonant") 
        
        
# # my_tuple = (1,2,3)
# # my1 = len(my_tuple)
# # print(my1)



# word = "kavyasaketh".lower()
# for ch in word:
#     if ch in "aeiou":
#         print("vowel")
        
        
        
# vowels = "aeiouAEIOU"
# text = "kavyasaketh"
# count = 0
# for ch in text:
#     if ch in vowels:
#         count +=1
# print("number of vowels:", count)


# n = 5
# fact = 1
# for i in range (1,n+1):
#     fact *= i
# print("factorial of number:", fact)


# n =4
# fact = 1
# i = 1
# while i <= n:
#     fact *= i
#     i += 1
# print("factorial of number:", fact)



# how to use .loc and .iloc for selecting data in a DataFrame
# import pandas as pd
# data = {'sid': [100,20,101,102],
#         'age': [30,20,40,40],
#         'names': ['raju','mahesh','kavya','divya']}
# df = pd.DataFrame(data, index = [1,2,3,4])
# print(df)

# #using .loc (label based indexing)
# #select a single row by label
# print(df.loc[1])

# #select multiple rows by labels
# print(df.loc[[2,4]])

# #select row and column by labels
# print(df.loc[2:4, ['sid','age']]) #2:4-- begin 2, end: 4-1 = 3==sid,names

# #using iloc(integer-location based indexing)
# #select a single row by integer position
# print(df.iloc[2])

# #select multiple rows by integer positions
# print("\nselect rows at integer positions 0 and 4 using .iloc")
# print(df.iloc[[0,4]])

# #select rows and columns by integer positions
# print(df.iloc[1:4,0:2]) #slicing 0 --first column, 2,1 --1 second column


# import pandas as pd
# df = pd.DataFrame({"A":[10,20], "B":[30,40]}, index=["x","y"])

# print(df.iloc[0])   # row by index number
# print(df.loc["y"])  # row by label



# lst = [10, 20, 4, 45, 42]
# # Method 1: Using sort
# lst.sort()
# print("Second largest:", lst[-2])


# for i, val in enumerate(["a","b"]):
#     print(i, val)



