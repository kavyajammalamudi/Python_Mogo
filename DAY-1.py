# Data types


# 1. Numeric Types
# int, float, complex

# Example:

#  a = 10       # int
# b = 3.14     # float
# c = 2 + 3j   # complex

#  print(type(a), type(b), type(c))


#  2. String (str)

# s = "Python Programming"

# String Methods:

# print(s.upper())           # Uppercase
# print(s.lower())           # Lowercase
# print(s.capitalize())      # Capitalize first letter
# print(s.find("thon"))      # Index of substring
# print(s.replace("Python", "Java"))  # Replace
# print(s.split())           # Split by whitespace



# 3. List (list)

# fruits = ["apple", "banana", "cherry"]


# List Methods:

# fruits.append("orange")         # Add item
# fruits.insert(1, "grape")       # Insert at index
# fruits.remove("banana")         # Remove item
# print(fruits.pop())             # Remove last
# print(fruits.index("apple"))    # Index of item
# print(len(fruits))              # Length
# fruits.sort()                   # Sort list
# fruits.reverse()                # Reverse


# 4. Tuple (tuple)

# t = (1, 2, 3, 2, 1)

 
# Tuple Methods:

# print(t.count(1))    # Count occurrences
# print(t.index(3))    # Index of value
  
 

# 5. Dictionary (dict)

# student = {"name": "Kavya", "age": 22, "course": "Python"}
 
 
# Dictionary Methods:

# print(student.keys())           # All keys
# print(student.values())         # All values
# print(student.items())          # All key-value pairs
# print(student.get("age"))       # Get value
# student.update({"grade": "A"})  # Add/Update
# student.pop("age")              # Remove key


# 6. Set (set)

# s = {1, 2, 3, 2, 1}


# Set Methods:

# s.add(4)                  # Add item
# s.update([5, 6])          # Add multiple items
# s.remove(2)               # Remove item
# print(s.union({7, 8}))    # Union
# print(s.intersection({1, 6}))  # Intersection
# print(s.difference({1}))       # Difference

 
# 7. Boolean (bool)

# a = True
# b = False
# print(a and b)      # Logical AND
# print(a or b)       # Logical OR
# print(not a)        # Logical NOT

# Type Casting:converting one data type to another data type

# integer type value:
# x = int(1)   # x will be 1
# y = int(2.8) # y will be 2
# z = int("3") # z will be 3

# Float type value
# x = float(1)     # x will be 1.0
# y = float(2.8)   # y will be 2.8
# z = float("3")   # z will be 3.0
# w = float("4.2") # w will be 4.2

# String type value
# x = str("s1") # x will be 's1'
# y = str(2)    # y will be '2'
# z = str(3.0)  # z will be '3.0'


# #Conversions:
# a = 3.14
# b = int(a)
# print(b)

# a = 0
# b = bool(a)
# print(b)

# a = 1
# b = bool(a)
# print(b)


# a = 5
# b = complex(a)
# print(b)

# a = [1,2,3]
# b= tuple(a)
# print(b)


# a = {'a':1,'b':2}
# b = list(a)
# print(b)

# #List:
# #methods of list
# a = [1,2,3]
# a.copy()
# print(a)

# a= [1,2,3]
# a.clear()
# print(a)

# a= [1,2,3]
# a.append(4)
# print(a)

# a = [1,2,3]
# a.remove(2)
# print(a)

# #Accessing the list items:
# list1 = ["apple", "banana", "cherry"]
# print(list1[1])

# list2 = ["apple", "banana", "cherry"]
# print(list2[-1])


# list3 = ["a", "b", "c", "d", "e", "f", "g"]
# print(list3[2:5])

# list4 =  ["a", "b", "c", "d", "e", "f", "g"]
# print(list4[:4])

# list =  ["a", "b", "c", "d", "e", "f", "g"]
# print(list[2:])

# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# print(thislist[-4:-1])

# #tuple:
# #methods of tuple

# tuple = ('a','e','i','o','u','a','e','e')
# x = tuple.count('e')
# print(x)

# tuple = (1,2,3,4)
# a = tuple.index(3)
# print(a)

# #set:
# set = {20,30,40}
# set.add(60)
# print(set)

# fruits = {"apple", "banana", "cherry"}
# fruits.pop()
# print(fruits)

# fruits =  {"apple", "banana", "cherry"}
# fruits.remove('apple')
# print(fruits)

# x = {"apple", "banana", "cherry"}
# y = {"google", "microsoft", "apple"}
# x.update(y)
# print(x)

# """"
# mydict = {'x': 5, 'y': 10}

# # Ensure 'list' is not redefined before this
# keys = list(mydict.keys())
# values = list(mydict.values())

# print("Keys:", keys)
# print("Values:", values)

# """



# mydict = {'a':1,'b':2}
# mydict.pop('b')
# print(mydict)

# mydict = {'a':1,'b':2}
# x = mydict.keys()
# print(x)

# mydict = {'a':1,'b':2}
# x = mydict.values()
# print(x)



# #Operators and Decision controls


# #operators:
# a = 10
# b = 3

# print("Addition:", a + b)
# print("Subtraction:", a - b)
# print("Multiplication:", a * b)
# print("Division:", a / b)
# print("Floor Division:", a // b)
# print("Modulus:", a % b)
# print("Exponentiation:", a ** b)

# print("\nAssignment Operators:")
# x = 5
# print("Initial x:", x)
# x += 3
# print("x += 3:", x)
# x -= 2
# print("x -= 2:", x)
# #x *= 2
# #print("x *= 2:", x)
# x **= 3
# print("x **= 3:", x)


#if statement: executes the code until the condition is true

# x=10
# if x>10:
#     print("x is greater than 10")
    


# x = int(input("enter a number:"))
# if x>20:
#     print("x is greater")
    
    
#if-else condition:
# x = 3
# if x%2==0:
#     print("x is even")
# else:
#     print("x is odd")
    

#if-elif-else:

# x=80
# if x>90:
#     print("grade A")
# elif x>80:
#     print("grade b")
# elif x>70:
#     print("grade c")
# else:
#     print("grade d")



# big = [20,30,40]
# print(max(big))

# x = 300
# y = 400
# z = 1000

# if x>y:
#     print("x is greater than y")
# elif y>z:
#     print("y is greater than z")
# else:
#     print("z is greater")


# num1 =int(input("enter first number"))
# num2 =int(input("enter second number"))
# num3 =int(input("enter third number"))
# if(num1>num2 and num1>num3):
#     print("gratest number is num1")
# elif(num2>num3 and num2>num1):
#     print("greatest number is num2")
# else:
#     print("greatest number is num3")
    
    
#nested if (if within if)

# a = 20
# b = 30
# c = 40

# if(a>b):
#     if(a>c):
#         print("a is greater than c")
#     else:
#         print("c is greater than a")
# else:
#     if(b>c):
#         print("b is greater than c")
#     else:
#         print("c is greater than b")



#What is type casting in Python? Give examples.
a = 10
b = float(a)
print(b)

x = 10.2
y = int(x)
print(y)

#Difference between append() and extend() in lists.
list = [1,2,3]
list.append(4)
print(list)

list1 = [10,20,30]
list2 = [40,50,60]
list1.extend(list2)
print(list1)

#Explain scope of variables in Python (Local, Global, Nonlocal).
a = 20 # global variable
def add():
    b=20 # b is local variable
    return a+b
res = add()
print(res)




            