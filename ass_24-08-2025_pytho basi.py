# 1. What are the built-in data types in Python?

# Definition:
# Python has several built-in data types grouped into categories:

# Numeric: int, float, complex

# Sequence: list, tuple, range

# Text: str

# Set types: set, frozenset

# Mapping type: dict

# Boolean: bool

# Binary types: bytes, bytearray, memoryview

x = 10           # int (whole number)
y = 3.14         # float (decimal number)
z = 2 + 3j       # complex number (real + imaginary)

s = "hello"      # string (text)
lst = [1, 2, 3]  # list (ordered, mutable collection)
tup = (1, 2, 3)  # tuple (ordered, immutable collection)

st = {1, 2, 3}   # set (unordered, unique elements)
d = {"a": 1, "b": 2}  # dictionary (key-value pairs)

b = True         # boolean (True/False)

# 2. What is the difference between mutable and immutable data types?

# Definition:

# Mutable → Can be changed after creation (e.g., list, dict, set)

# Immutable → Cannot be changed after creation (e.g., int, float, str, tuple)

# Mutable example: List
lst = [1, 2, 3]      # Create a list
lst[0] = 100         # Modify element at index 0  allowed
print(lst)           # Output: [100, 2, 3]

# Immutable example: String
s = "hello"          # Create a string
#s[0] = 'H'         #  Not allowed (immutable)
s = "Hello"          # Creates a new string object 
print(s)             # Output: Hello

# 3. Explain the difference between list, tuple, set, and dictionary.

# Definition:

# List: Ordered, mutable, allows duplicates.

# Tuple: Ordered, immutable, allows duplicates.

# Set: Unordered, mutable, no duplicates.

# Dictionary: Key-Value pairs, keys must be unique.

lst = [1, 2, 2, 3]         # List → duplicates allowed
tup = (1, 2, 2, 3)         # Tuple → immutable, duplicates allowed
st = {1, 2, 2, 3}          # Set → removes duplicates → {1, 2, 3}
d = {"a": 1, "b": 2}       # Dictionary → key-value pairs

# 4. How do you check the type of a variable in Python?

# Definition:
# Use the type() function to check the class of a variable.

x = [1, 2, 3]       # List
print(type(x))      # Output: <class 'list'>

# 5. What is the difference between is and ==?

# Definition:

# == → compares values.

# is → compares memory identity (object location).

a = [1, 2]
b = [1, 2]

print(a == b)   # True → values are equal
print(a is b)   # False → different memory objects

# 6. How do you convert between list, tuple, and set?

# Definition:
# You can use built-in functions list(), tuple(), set() for conversion.

lst = [1, 2, 3]          # List
tup = tuple(lst)          # Convert list → tuple
st = set(lst)             # Convert list → set
lst2 = list(st)           # Convert set → list

print(tup, st, lst2)      # (1, 2, 3) {1, 2, 3} [1, 2, 3]

# 7. What are Python’s numeric types and how are they different?

# Definition:

# int → whole numbers.

# float → decimal numbers.

# complex → real + imaginary.

x = 10             # int → whole number
y = 3.14           # float → decimal number
z = 2 + 3j         # complex → has imaginary part

print(type(x))     # <class 'int'>
print(type(y))     # <class 'float'>
print(type(z))     # <class 'complex'>

# 8. What is the difference between strings and bytes in Python?

# Definition:

# String (str) → sequence of Unicode characters (text).

# Bytes (bytes) → sequence of raw byte values (binary data).

s = "hello"              # string (text)
b = b"hello"             # bytes (binary)

print(s, type(s))        # hello <class 'str'>
print(b, type(b))        # b'hello' <class 'bytes'>



# 9. What is the difference between if, elif, and else?

# Definition:

# if → First condition check.

# elif → Used when there are multiple conditions. Runs only if previous conditions are false.

# else → Runs when none of the above conditions are true.

x = 10

if x > 10:                 # First condition check
    print("Greater")        # Runs if x is greater than 10
elif x == 10:              # Runs if x is equal to 10
    print("Equal")         
else:                      # Runs if all previous conditions are false
    print("Smaller")

# 10. Can you write an if statement in a single line?

# Definition:
# Yes , Python allows single-line if-else statements using ternary operator.

x = 5
print("Even") if x % 2 == 0 else print("Odd")  

# If condition true → prints "Even"+
# Else → prints "Odd"

# 11. What is the difference between nested if and multiple if statements?

# Definition:

# Nested if → one if inside another if. Used when conditions depend on each other.

# Multiple ifs → independent conditions, all can be checked.

# Nested if
x = 15
if x > 10:                   # First check
    if x < 20:               # Second check inside
        print("Between 10 and 20")  

# Multiple if (independent checks)
if x > 10:
    print("Greater than 10")
if x < 20:
    print("Less than 20")
# Both can run, not dependent on each other

# 12. How do logical operators (and, or, not) work in conditions?

# Definition:

# and → True if both conditions are true.

# or → True if any one condition is true.

# not → Negates the condition.

x = 10

print(x > 5 and x < 20)   # True (10 > 5 and 10 < 20)
print(x > 15 or x < 20)   # True (second condition is true)
print(not(x > 5))         # False (since x > 5 is True, not makes it False)

# 13. How can if conditions check if values exist in Python?

# Definition:
# We use membership operator in to check if a value exists in a list, tuple, set, or string.

lst = [1, 2, 3]

if 2 in lst:                 # Check if 2 exists in list
    print("Exists")           # Runs since 2 is present

if 5 not in lst:              # Check if 5 does not exist
    print("Not Found")        # Runs since 5 is not in list

# 14. Can conditions be combined with membership operators (in, not in)?

# Definition:
# Yes we can combine them with and, or, etc..

s = "python"

if "py" in s and "java" not in s:  
    print("Contains py but not java")  
# "py" exists → True
# "java" not in string → True
# Both True → statement runs

# 15. How does Python treat None in conditional statements?

# Definition:

# None is considered False in Boolean context.

# It means "nothing" or "no value"

x = None
if x:                         # None is False → condition fails
    print("Not None")
else:                         # Runs since condition failed
    print("It is None")   



# 16. What is the difference between for and while loops in Python?

# Definition:

# for loop → Used when we know the number of iterations. Works with sequences (list, tuple, range, etc.) executes until the condition falsed

# while loop → Used when we don’t know how many times to run; it depends on a condition.  Executes as long as the condition is True.

# for loop example
for i in range(5):        # Loops from 0 to 4
    print(i)              # Prints each value

# while loop example
i = 0                     # Start with 0
while i < 5:              # Loop until condition becomes False
    print(i)              # Print current value
    i += 1                # Increment i

# 17. What is the use of the range() function in loops?

# Definition:
# range(start, stop, step) generates a sequence of numbers, commonly used in loops.

# start → beginning number (default = 0)

# stop → end (exclusive)

# step → difference between numbers (default = 1)

# range(start, stop, step)
for i in range(1, 6, 2):   # Starts at 1, ends before 6, step = 2
    print(i)               # Output: 1, 3, 5

# 18. What is the difference between break, continue, and pass?

# Definition:

# break → Stops the loop completely.

# continue → Skips current iteration, goes to next.

# pass → Does nothing (used as a placeholder).

for i in range(5):         # Loop from 0 to 4
    if i == 2:
        continue           # Skip printing 2
    if i == 4:
        break              # Stop loop when i = 4
    if i == 1:
        pass               # Do nothing, just placeholder
    print(i)               # Prints 0, 1, 3

# 19. How do you use else with loops?

# Definition:

# A loop can have an else block.

# The else block executes if the loop finishes without hitting a break.

for i in range(3):         # Loop runs 0,1,2
    print(i)
else:
    print("Loop finished without break")   # Runs after loop ends normally

for i in range(3):         
    if i == 1:
        break              # Breaks loop at i=1
    print(i)
else:
    print("Loop finished")  # Will not run because loop broke

# 20. How do you use enumerate() in loops?

# Definition:

# enumerate() adds an index counter to a sequence.

# Returns (index, value) pairs.

names = ["Alice", "Bob", "Charlie"]

for idx, val in enumerate(names):   # idx = index, val = element
    print(idx, val)                 # Prints: (0, Alice), (1, Bob), (2, Charlie)

# 21. How do you use nested loops in Python?

# Definition:

# A nested loop means one loop inside another loop.

# Useful for working with grids, matrices, patterns.

for i in range(2):             # Outer loop (runs 2 times)
    for j in range(3):         # Inner loop (runs 3 times for each i)
        print(i, j)            # Prints pairs like (0,0), (0,1), (0,2), (1,0)...
        
        
# Multiplication table of 2
for i in range(1, 11):     # Loop from 1 to 10
    print("2 x", i, "=", 2 * i)
    

# Full multiplication tables (1 to 10)
for i in range(1, 11):          # Number whose table we want
    for j in range(1, 11):      # Multiplier
        print(i, "x", j, "=", i * j)


# 22. How do you iterate through a dictionary?

# Definition:

# Use .items() to get key-value pairs.

# Use .keys() for keys, .values() for values.

d = {"a": 1, "b": 2, "c": 3}

# Iterate through key-value pairs
for k, v in d.items():
    print(k, v)         # Prints (a,1), (b,2), (c,3)

# Only keys
for k in d.keys():
    print(k)            # Prints a, b, c

# Only values
for v in d.values():
    print(v)            # Prints 1, 2, 3
    
    
# 23. How do you define a function in Python?

# Definition:

# A function is a block of code that performs a specific task.

# Defined using the def keyword.

# Can take parameters and return values.

def greet(name):                 # Define a function with parameter 'name'
    return f"Hello {name}"       # Return a greeting message

print(greet("Kavya"))            # Call the function → Output: Hello Kavya

# 24. What is the difference between return and print?

# Definition:

# return → gives back a value to the caller (can be reused).

# print → only displays output on the screen (no value returned).

# def add(a, b):
#     return a + b                 # Returns the result, not printed directly
# result = add(2, 3)               # result stores value 5
# print(result)                    # Prints 5


def add(a, b):          # Function definition with parameters a and b
    return a + b        # return sends the result back to the caller

result = add(2, 3)      # Function call, return value is stored in 'result'
print(result)           # Prints the value stored in 'result'


def add_print(a, b):
    print(a + b)                 # Only prints value

add_print(2, 3)                  # Prints 5 but cannot be reused

# 25. What are default arguments in functions?

# Definition:

# Default arguments provide a value if the caller doesn’t pass one.

def greet(name="Guest"):         # Default value = "Guest"
    print("Hello", name)

greet()                          # Uses default → Output: Hello Guest
greet("Kavya")                   # Uses given value → Output: Hello Kavya

# 26. What are keyword arguments in functions?

# Definition:

# Keyword arguments allow specifying values by parameter name, not order.

def student(name, age):
    print("Name:", name, "Age:", age)

student(age=21, name="Kavya")    # Order doesn’t matter → Output: Name: Kavya Age: 21

# 27. What are *args and **kwargs?

# Definition:

# *args → collects extra positional arguments as a tuple.

# **kwargs → collects extra keyword arguments as a dictionary.

def fun(*args, **kwargs):
    print("Args:", args)         # Tuple of values
    print("Kwargs:", kwargs)     # Dictionary of key-value pairs

fun(1, 2, 3, a=10, b=20)
# Args: (1, 2, 3)
# Kwargs: {'a': 10, 'b': 20}

# 28. What is recursion?

# Definition:

# A function calling itself to solve a smaller version of a problem.

# Must have a base case to avoid infinite loop.

def factorial(n):
    if n == 0:                   # Base case
        return 1
    return n * factorial(n - 1)  # Recursive call

print(factorial(5))              # Output: 120

# 29. What is the difference between local and global variables?

# Definition:

# Global variable → defined outside all functions, accessible everywhere.

# Local variable → defined inside a function, accessible only inside it.

x = 10                           # Global variable

def fun():
    global x                     # Use global variable inside function
    x = 20                       # Modify global x
    y = 30                       # Local variable
    print("Inside:", x, y)

fun()                            # Inside: 20 30
print("Outside:", x)             # Outside: 20

# 30. What are lambda functions? How do you use map, filter, and reduce?

# Definition:

# Lambda function → anonymous (one-line) function.

# map() → applies function to each element.

# filter() → filters elements based on condition.

# reduce() → reduces sequence to a single value.

from functools import reduce

# Lambda function
square = lambda x: x**2
print(square(5))                 # Output: 25

nums = [1, 2, 3, 4]

# map → apply function to each element
print(list(map(lambda x: x*2, nums)))   # [2, 4, 6, 8]

# filter → keep only even numbers
print(list(filter(lambda x: x%2==0, nums)))   # [2, 4]

# reduce → sum of all numbers
print(reduce(lambda a, b: a+b, nums))   # 10





#26-08-2025


#1.Check Positive, Negative, or Zero
num = int(input("Enter a number: "))   # take input from user

if num > 0:    # check if number is greater than 0
    print("Positive")
elif num < 0:  # check if number is less than 0
    print("Negative")
else:          # if number is neither >0 nor <0
    print("Zero")


#2. Check Even or Odd
num = int(input("Enter a number: "))   # take input

if num % 2 == 0:   # if divisible by 2 → even
    print("Even")
else:              # otherwise odd
    print("Odd")


#3. Largest of Three Numbers (Nested if)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b:              # compare a and b
    if a >= c:          # if a >= c also
        print("Largest:", a)
    else:
        print("Largest:", c)
else:                   # if b > a
    if b >= c:
        print("Largest:", b)
    else:
        print("Largest:", c)


#4. Leap Year Check
year = int(input("Enter year: "))

# Leap year rules:
# divisible by 4 and not divisible by 100 OR divisible by 400
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


#5. Vowel or Consonant
ch = input("Enter a character: ").lower()   # convert input to lowercase

if ch in 'aeiou':   # check if in vowel list
    print("Vowel")
else:
    print("Consonant")
    
    
#using for with the word

word = "kavyasaketh".lower()
for ch in word:
    if ch in "aeiou":
        print("vowel")
    else:
        print("consonant") 


#6. Age Group Classification
age = int(input("Enter age: "))

if age < 13:
    print("Child")
elif 13 <= age <= 19:
    print("Teenager")
elif 20 <= age <= 59:
    print("Adult")
else:
    print("Senior")


#7. Student Grade
marks = int(input("Enter marks: "))

# check range of marks and assign grade
if 90 <= marks <= 100:
    print("Grade A")
elif 80 <= marks <= 89:
    print("Grade B")
elif 70 <= marks <= 79:
    print("Grade C")
elif 60 <= marks <= 69:
    print("Grade D")
else:
    print("Grade E")


#8. First 10 Natural Numbers (while loop)
i = 1
while i <= 10:         # repeat till 10
    print(i, end=" ")  # print numbers in same line
    i += 1             # increase counter


#9. Multiplication Table
num = int(input("Enter a number: "))

for i in range(1, 11):                        # loop from 1 to 10
    print(f"{num} x {i} = {num * i}")         # print multiplication table


#10. Even Numbers (1 to 50)
for i in range(2, 51, 2):   # step of 2 prints only even numbers
    print(i, end=" ")
    
    
# Print even numbers from 1 to 50 using while loop
i = 2   # start from 2 (first even number)
while i <= 50:

    print(i, end=" ")
    i += 2   # increase by 2 each time (only evens)


#11. Sum of 1 to n
n = int(input("Enter n: "))
total = 0

for i in range(1, n+1):    # add numbers from 1 to n
    total += i

print("Sum =", total)


#12. Factorial (while loop)
n = int(input("Enter a number: "))
fact = 1
i = 1

while i <= n:     # multiply numbers 1 to n
    fact *= i
    i += 1
print("Factorial =", fact)



#13. Reverse a Number
num = int(input("Enter a number: "))
rev = 0

while num > 0:
    digit = num % 10          # get last digit
    rev = rev * 10 + digit    # append digit to reverse
    num //= 10                # remove last digit

print("Reversed Number:", rev)


#14. Sum of Digits
num = int(input("Enter a number: "))
total = 0

while num > 0:
    total += num % 10    # add last digit
    num //= 10           # remove last digit

print("Sum of Digits:", total)


#15. Count Digits
num = int(input("Enter a number: "))
count = 0

while num > 0:
    count += 1        # increase digit count
    num //= 10        # remove last digit

print("Number of digits:", count)


#16. Skip Multiples of 5
for i in range(1, 101):
    if i % 5 == 0:    # if multiple of 5, skip
        continue
    print(i, end=" ")


#17. Keep Taking Input until 0
total = 0

while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:   # break when input is 0
        break
    total += num   # keep adding numbers

print("Sum =", total)


#18. Prime Number Check
num = int(input("Enter a number: "))
is_prime = True

if num <= 1:               # 0 and 1 are not prime
    is_prime = False
else:
    for i in range(2, int(num**0.5) + 1):   # check till sqrt(num)
        if num % i == 0:   # divisible → not prime
            is_prime = False
            break

if is_prime:
    print("Prime")
else:
    print("Not Prime")


#19. Fibonacci Series
n = int(input("Enter number of terms: "))
a, b = 0, 1

for i in range(n):
    print(a, end=" ")   # print current term
    a, b = b, a + b     # update values


#20. Star Pattern (Nested Loops)
rows = int(input("Enter number of rows: "))

for i in range(1, rows+1):      # outer loop controls rows
    for j in range(i):          # inner loop controls stars
        print("*", end=" ")
    print()                     # new line after each row








# #27/08/2025
# #1. Write a Python program to create a list and print all elements.

# my_list = [10, 20, 30, 40, 50]
# print("List Elements:", my_list)


# #2. Write a program to add an element to the end of a list.

# my_list = [1, 2, 3]
# my_list.append(4)
# print("After append:", my_list)


# #3. Write a program to insert an element at a specific index.

# my_list = [10, 20, 30]
# my_list.insert(1, 15)
# print("After insert:", my_list)


# #4. Write a program to extend a list with another list.

# list1 = [1, 2, 3]
# list2 = [4, 5, 6]
# list1.extend(list2)
# print("After extend:", list1)


# #5. Write a program to remove an element using remove()

# my_list = [10, 20, 30, 40]
# my_list.remove(30)
# print("After remove:", my_list)


# #6. Write a program to remove an element using pop()

# my_list = [10, 20, 30]
# popped = my_list.pop()
# print("Popped element:", popped)
# print("After pop:", my_list)


# #7. Write a program to delete an element using del.

# my_list = [10, 20, 30, 40]
# del my_list[2]
# print("After del:", my_list)


# #8. Write a program to reverse a list.

# my_list = [1, 2, 3, 4, 5]
# my_list.reverse()
# print("After reverse:", my_list)


# #9. Write a program to sort a list in ascending and descending order.

# numbers = [5, 2, 9, 1, 7]
# numbers.sort()
# print("Ascending:", numbers)
# numbers.sort(reverse=True)
# print("Descending:", numbers)


# #10. Write a program to find the maximum and minimum element in a list.

# numbers = [5, 2, 9, 1, 7]
# print("Max:", max(numbers))
# print("Min:", min(numbers))


# #11. Write a program to count the occurrences of an element in a list

# nums = [1, 2, 2, 3, 2, 4]
# print("Count of 2:", nums.count(2))


# #12. Write a program to check if an element exists in a list.

# nums = [10, 20, 30, 40]
# if 30 in nums:
#     print("30 exists in the list")
# else:
#     print("30 not found")



# #13. Write a Python program to create a tuple and print all elements.

# my_tuple = (10, 20, 30, 40)
# print("Tuple Elements:", my_tuple)


# #14. Write a program to create a tuple with a single element.

# single = (5,)
# print("Single element tuple:", single)


# #15. Write a program to access elements of a tuple using indexing.

# my_tuple = (10, 20, 30, 40)
# print("First element:", my_tuple[0])
# print("Last element:", my_tuple[-1])


# #16. Write a program to slice a tuple.

# my_tuple = (10, 20, 30, 40, 50)
# print("Slice (1:3):", my_tuple[1:3])


# #17. Write a program to unpack a tuple into variables.

# my_tuple = (10, 20, 30)
# a, b, c = my_tuple
# print("Unpacked:", a, b, c)


# #18. Write a program to convert a tuple into a list and modify it.

# my_tuple = (10, 20, 30)
# temp = list(my_tuple)
# temp.append(40)
# print("Modified List:", temp)


# #19. Write a program to find the length of a tuple.

# my_tuple = (10, 20, 30, 40)
# print("Length:", len(my_tuple))


# #20. Write a program to count the occurrences of an element in a tuple.

# t = (1, 2, 2, 3, 2, 4)
# print("Count of 2:", t.count(2))



# #21. Write a Python program to create a set and print all elements.

# my_set = {10, 20, 30, 40}
# print("Set Elements:", my_set)


# #22. Write a program to add single and multiple elements to a set.

# my_set = {1, 2}
# my_set.add(3)
# my_set.update([4, 5, 6])
# print("After add/update:", my_set)


# #23. Write a program to remove an element using remove().

# my_set = {10, 20, 30}
# my_set.remove(20)
# print("After remove:", my_set)


# #24. Write a program to remove an element using discard().

# my_set = {10, 20, 30}
# my_set.discard(50)   # No error if not found
# print("After discard:", my_set)


# #25. Write a program to remove an element using pop().

# my_set = {10, 20, 30, 40}
# removed = my_set.pop()
# print("Popped element:", removed)
# print("After pop:", my_set)


# #26. Write a program to perform union of two sets.

# A = {1, 2, 3}
# B = {3, 4, 5}
# print("Union:", A | B)


# #27. Write a program to perform intersection of two sets.

# A = {1, 2, 3}
# B = {2, 3, 4}
# print("Intersection:", A & B)


# #28. Write a program to perform difference of two sets.

# A = {1, 2, 3, 4}
# B = {3, 4, 5}
# print("Difference (A-B):", A - B)


# #29. Write a program to perform symmetric difference of two sets.

# A = {1, 2, 3}
# B = {3, 4, 5}
# print("Symmetric Difference:", A ^ B)


# #30. Write a program to check subset and superset relationship between two sets.

# X = {1, 2}
# Y = {1, 2, 3, 4}
# print("X subset of Y?", X.issubset(Y))
# print("Y superset of X?", Y.issuperset(X))\\
    
    
    
    
#29-09-2025    

# 1. What is a dictionary in Python, and how is it different from lists and sets? Can you give me an example?

# A dictionary in Python is a collection of key-value pairs.

# Keys are unique and immutable, while values can be of any type.

# Difference:

# List → ordered collection, accessed by index.

# Set → unordered collection of unique elements.

# Dictionary → unordered collection of key-value pairs.



my_dict = {"name": "rhea", "age": 10, "city": "Hyderabad"}
print(my_dict)


#2. How do you create an empty dictionary and a dictionary with initial values?


# Empty dictionary
empty_dict = {}

# Dictionary with values
student = {"id": 1, "name": "rhea", "marks": 95}

print(empty_dict)
print(student)


#3. How can you access, add, update, and delete elements in a dictionary?

person = {"name": "rhea", "age": 10}

# Access
print(person["name"])

# Add
person["city"] = "Hyderabad"

# Update
person["age"] = 23

# Delete
del person["city"]

print(person)


#4. What is the difference between dict.get() and accessing a key directly with []?


person = {"name": "Kavya"}

# Using []
print(person["name"])   # Kavya
# print(person["age"])  # Error (KeyError)

# Using get()
print(person.get("age"))       # None
print(person.get("age", 10))    # 0 (default value)


#5. How can you check if a key exists in a dictionary?

person = {"name": "rhea", "age": 10}

if "age" in person:
    print("Key exists")
else:
    print("Key not found")


#6. How do you loop through keys, values, and key-value pairs in a dictionary?


student = {"id": 1, "name": "Kavya", "marks": 95}

# Keys
for key in student.keys():
    print(key)

# Values
for value in student.values():
    print(value)

# Key-value pairs
for key, value in student.items():
    print(key, ":", value)


#7. What is dictionary comprehension? Can you write an example?

#Dictionary comprehension is a concise way to create dictionaries.


squares = {x: x*x for x in range(1, 6)}
print(squares)


#8. How do update() and setdefault() methods work in dictionaries?

person = {"rhea": "Kavya"}

# update()
person.update({"age": 10, "city": "Hyderabad"})

# setdefault()
person.setdefault("gender", "Female")  # adds if not exists
person.setdefault("age", 25)           # won't change existing value

print(person)


#9. How to add, update, count, and delete using dictionary? Give me an example.

fruits = {"apple": 2, "banana": 3}

# Add
fruits["orange"] = 5

# Update
fruits["apple"] = 4

# Count (get value)
print("Apple count:", fruits["apple"])

# Delete
del fruits["banana"]

print(fruits)


#10. How can int, float, and str records in dictionary store? Give me an example.

data = {
    "id": 101,          # int
    "price": 99.99,     # float
    "name": "john"     # str
}
print(data)

# 11. Generate a list of squares using list comprehension.

# Definition:
# List comprehension provides a concise way to create lists. Here, we generate a list containing the square of each number.

# List of numbers
squares = [3, 2, 5, 7, 8, 4, 9, 6]

# Using list comprehension to generate squares of numbers
squares = [x*x for x in [3, 2, 5, 7, 8, 4, 9, 6]]

# Printing the result
print(squares)   

# 12. Extract even numbers from a list using list comprehension. Find evens and odds.
# Original list of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# List comprehension for even numbers
evens = [x for x in numbers if x % 2 == 0]

# List comprehension for odd numbers
odds = [x for x in numbers if x % 2 != 0]

# Printing both lists
print("Evens:", evens)   
print("Odds:", odds)    


# 13. Convert a list of strings to uppercase using list comprehension.

# Definition:
# We can apply a function (like .upper()) to each element of a list using comprehension.

# List of words
words = ["hello", "world", "python"]

# Convert each word to uppercase using list comprehension
upper_words = [w.upper() for w in words]

# Print result
print(upper_words)   # Output: ['HELLO', 'WORLD', 'PYTHON']

# Dictionary Comprehension Questions
# 14. Create a dictionary of numbers and their squares.

# Definition:
# Dictionary comprehension allows creating dictionaries in a single line. Here, keys are numbers and values are their squares.

# Creating dictionary with numbers and their squares
squares = {x: x*x for x in range(1, 6)}

# Print the dictionary
print(squares)   

# 15. Swap keys and values in a dictionary.

# Definition:
# We can interchange dictionary keys and values using dictionary comprehension.

# Original dictionary
my_dict = {"a": 1, "b": 2, "c": 3}

# Swapping keys and values
swapped = {v: k for k, v in my_dict.items()}

# Print swapped dictionary
print(swapped)  

# 16. Filter dictionary to keep only even values.

# Definition:
# Dictionary comprehension can also filter elements using conditions. Here, we keep only items with even values.

# Original dictionary
numbers = {"a": 1, "b": 2, "c": 3, "d": 4}

# Filtering only even values
even_dict = {k: v for k, v in numbers.items() if v % 2 == 0}

# Print result
print(even_dict)   

# 17. Count frequency of characters in a string.

# Definition:
# We can count occurrences of each character in a string using dictionary comprehension.

# Input string
text = "banana"

# Dictionary comprehension to count frequency of each character
freq = {ch: text.count(ch) for ch in set(text)}

# Print result
print(freq)   



# Generator Functions
# 18. Simple generator of numbers (print 1 to 10)

# Definition:
# A generator function in Python uses the yield keyword to return values one by one instead of returning the whole result at once. It helps in memory efficiency.

# Generator function to yield numbers from 1 to 10
def generate_numbers():
    for i in range(1, 11):   # loop from 1 to 10
        yield i              # yield returns value one by one

# Using the generator
for num in generate_numbers():
    print(num)   

# 19. Generate squares values

# Definition:
# We can also generate square values using a generator function by applying i*i inside yield.

# Generator function to yield squares of numbers 1 to 5
def generate_squares():
    for i in range(1, 6):       # loop from 1 to 5
        yield i * i             # yield the square of i

# Using the generator
for square in generate_squares():
    print(square) 

# 20. Even number generator

# Definition:
# A generator that yields only even numbers.

# Generator function to yield even numbers up to 20
def even_numbers():
    for i in range(2, 21, 2):   # loop from 2 to 20 with step 2
        yield i                 # yield the even number

# Using the generator
for num in even_numbers():
    print(num)   

# 21. Countdown generator (each letter)

# Definition:
# A generator that performs a countdown from a given number.

# Generator function for countdown
def countdown(n):
    while n > 0:           # run until n becomes 0
        yield n            # yield current value of n
        n -= 1             # decrease n by 1 in each step

# Using the generator
for val in countdown(5):
    print(val)   

# 22. Character generator from a string

# Definition:
# Generator that yields characters of a string one by one.

# Generator function to yield each character of a string
def char_generator(text):
    for ch in text:       # iterate over each character
        yield ch          # yield one character at a time

# Using the generator
for char in char_generator("Kavya"):
    print(char)  

# Iterator Functions
# 23. Basic iterator from a list

# Definition:
# An iterator is an object that allows you to traverse through elements of a collection (list, tuple, etc.) using iter() and next().

num = [1, 2, 3]          # a list of numbers
it = iter(num)           # create iterator object from list

print(next(it))  # prints 1
print(next(it))  # prints 2
print(next(it))  # prints 3

# 24. Iterator from a string

# Definition:
# Strings are also iterable, so we can create an iterator from them.

text = "Hello"           # a string
it = iter(text)          # create iterator from string

print(next(it))  # prints 'H'
print(next(it))  # prints 'e'
print(next(it))  # prints 'l'
print(next(it))  # prints 'l'
print(next(it))  # prints 'o'

# 25. Using for loop (internally uses iter() & next())

# Definition:
# A for loop internally uses iter() and next() to get items from a sequence.

numbers = [10, 20, 30]     # list of numbers

for num in numbers:        # for loop automatically calls iter() and next()
    print(num)             

# 26. Iterator over a tuple

# Definition:
# We can also create an iterator from a tuple.

tup = (100, 200, 300)     # tuple
it = iter(tup)            # create iterator from tuple

print(next(it))  # prints 100
print(next(it))  # prints 200
print(next(it))  # prints 300

# 27. Manually looping with iter() and next()

# Definition:
# We can manually loop through a list using while and handle StopIteration exception.

fruits = ["apple", "banana", "cherry"]  # list of fruits
it = iter(fruits)                       # create iterator

while True:
    try:
        print(next(it))   # get next item
    except StopIteration: # when no more items, exit loop
        break
    
    
#13/09/2025 
#1. write program to swap two numbers without using a third variable
#swapping means exchanging values of two variables

a,b = 5,10
a,b = b,a
print(a,b)

#2. Reverse a string in python
#Reversing means printing characters from last to first

s = "madam"
print(s[::-1])

#3.check if a string is a palindrome
s = "madam"
if s == s[::-1]:
    print("palindrome")
else:
    print("not palindrome")
    
#4 . Find frequency of each character in a string
#count how many times each character appears

#string to check frequency

s = "programming"
#empty dictionary to store character frequencies
freq = {}
#loop through character in the string
for ch in s:
    #freq.get(ch,0) ---return value of 'ch' if present , otherwise 0
#then we add +1 to increase the count
    freq[ch] = freq.get(ch,0) +1
#print the final freq dictionary
print(freq)

#another method

from collections import Counter
s = "priogramming"
freq = Counter(s)
print(freq)

#another method:

s = "prigramming"
freq = {ch: s.count(ch) for ch in set()}
print(freq)

#5.Explain if-elif-else with example
#used for decision maling(multiple conditions)

x=0
if x > 0:
    print("positive")
elif x == 0:
    print("zero")
else:
    print("negative")

#6. what is for loop in python
#Executes block of code repeatedly over a sequence

for i in range(1,6):
    print(i)
    
#7.Difference between for loop and while loop
#for loop: used when number of iterations known
#while: runs until a condition is false

for i in range(3):
    print(i)

i=0
while i < 3:
    print(i)
    i+=1 
    
#8. what are iterators in python
#object with _iter_() and _next_ to transverse elements

nums = [1,2,3]
it = iter(nums)
print(next(it))
print(next(it))

#9.what are generators in python
#functions that yield values one by one using yield

# Define a generator function
def gen():
    for i in range(3):      # Loop runs from 0 to 2
        yield i             # Instead of returning all at once, yield one value at a time

# Using the generator
for val in gen():           # Each call to gen() gives the next value
    print(val)

#method:2

# Generator for even numbers up to n
def even_numbers(n):
    for i in range(0, n+1, 2):
        yield i

# Using the generator
for num in even_numbers(10):
    print(num)


#method:3

def squares(n):
    for i in range(1, n+1):
        yield i * i

gen_obj = squares(5)

print(next(gen_obj))  # 1
print(next(gen_obj))  # 4
print(next(gen_obj))  # 9

#10.explain break,continue and pass

#break : exits loop
#continue : skips current iteration
#pass : placheolder, does nothing

#11. what is enumerate()
#it returns index with element while looping

for i, val in enumerate(["a","b"]):
    print(i,val)
    
#12.Difference between map(), filter(),and reduce()

#map(): applies function to each element
#filter(): filters elements baed on condition
#reduce(): reduces sequence to single value

from functools import reduce
nums=[1,2,3,4]
print(list(map(lambda x:x*2,nums)))  
print(list(filter(lambda x:x%2==0,nums)))  
print(reduce(lambda x,y:x+y,nums))  

#13.how do you define a function in python
#funcition is a block of code which perform a specific task

def add(a,b):
    return a+b
print(add(5,5))

#14. explain *args and **kwargs
#*args----variable length positional args(tuple)
#*kwargs---variable length keyword args(dict)

def demo(*args,**kwargs):
    print(args,kwargs)
demo(1,2,3,name= "kavya")

#15.what are default arguments in python
#parameters with default values

def greet(name = "guest"):
    print("Hello", name)
greet() 

#Exceptions

#16.what are exceptions in python
#Runtime errors that stop program execution

#17.Difference between error and exception
#error: serious issue, program crash(eg: syntaxerror)
#Exception: can be handled(eg:ZeroDivisionError)


#18.How to handle exceptions in python
#use try-except block

try:
    x=10/0
except ZeroDivisionError:
    print("cannot divide by zero")
    
#19.explain try-except-finally
#try---code that may cause exception
#except---handles exception
#finally ---always executes

try:
    x=5/0
except:
    print("Error")
finally:
    print("Always runs")
    
#20.explain read(,readline(),readlines()
#read()--reads entire file
#readlines()--reads one line
#readlines()--reads all lines into list


#21.Dufference between wite() and writelines()
#write()--writes single string
#writelines()--writes list of strings

#22.what is file object in python
#An object created using open() that represents a file
f = open("data.txt" , "r")
print(type(f))

#23.explain the with open() ststement
#context manager that auto closes file
with open("data.txt","r") as f:
    print(f.read())
    
#24.how to handle csv files in python
#use csv module or pandas
import pandas as pd
df = pd.read_csv("data.csv")
print(df.head())



#25.#how to pickle and unpickle objects in python
#pickling: serialize python object
#unpickling = deserialize
import pickle               # 1. import the pickle module (provides serialization functions)

data = {"a": 1, "b": 2}     # 2. a Python object (here: a simple dict) to be serialized

# 3. open a file named "file.pkl" in write-binary mode ("wb") and bind it to f
#    using `with` (context manager) so the file is automatically closed afterwards
with open("file.pkl", "wb") as f:
    pickle.dump(data, f)    # 4. serialize `data` and write the binary bytes into the open file `f`

# 5. open the same file in read-binary mode ("rb") to load the object back
with open("file.pkl", "rb") as f:
    obj = pickle.load(f)    # 6. read the binary content and reconstruct the original Python object

print(obj)                  # 7. print the unpickled object (should be {"a": 1, "b": 2})


#26.remove duplicates from astring
s = "programming"
print("".join(set(s)))


#27.Find the second largest element in a list
nums =[10,20,2,3]
nums.sort()
print(nums[-2])

#28.find second largest element in a list
nums = [10,20,5,15]
print(max(nums))

#remove duplicates from a list
nums = [1,2,3,4]
print(list(set(nums)))

#reverse a list without using reverse()
nums = [1,2,3,4]
print(nums[::-1])
#31.find common element         
a = [1,2,3];  b = [2,3,4]
print(list(set(a)&set(b)))

#32. convert a list to a tuple and vice versa
lst = [1,2,3]
tpl = tuple(lst)
print(list(tpl))

#33. find max and min in a tuple
tpl = (4,5,9)
print(max(tpl),min(tpl))

#34.find union of 2 sets
a = {1,2}; b={2,3}
print(a|b)

#35.find the intersection of 2 sets
print(a&b)

#36.find the difference of two sets
print(a-b)

#37.find the symmetric difference of 2 sets
print(a^b)


#sort a dict by values
d={"a":3,"b":1,"c":2}
print(dict(sorted(d.items(), key=lambda x:x[1])))

#39.remove duplicate dictionary entries
d={"a":1,"b":2,"c":1}
res={}
for k,v in d.items():
    if v not in res.values():
        res[k]=v
print(res)

#40. check if a key exist in a dictionary
d={"a":1,"b":2}
print("a" in d)

#41. invert keys and values in a dictionary
d={"a":1,"b":2}
print({v:k for k,v in d.items()})


#42.find common keys in two dicts
d1={"a":1,"b":2}; d2={"b":3,"c":4}
print(d1.keys() & d2.keys())

#43.create a 1d,2d, 3d numpy arrays
import numpy as np
print(np.array([1,2,3]))
print(np.array([[1,2],[3,4]]))
print(np.array([[[1,2],[3,4]],[[5,6],[7,8]]]))


#44.check shape size and dtype of an array
arr=np.array([[1,2,3],[4,5,6]])
print(arr.shape, arr.size, arr.dtype)


#45.create an array of zeros/ones/identity ,matrix
print(np.zeros((2,2)))
print(np.ones((2,2)))
print(np.identity(3))

#46.perform element wise add,sub,mul,div
a=np.array([1,2,3])
b=np.array([4,5,6])
print(a+b, a-b, a*b, a/b)

# 47) Difference between Pandas Series and DataFrame.

# Series → 1D labeled array.

# DataFrame → 2D table with rows & columns.


#48. create a series from list,dict amd numpy array
import pandas as pd
import numpy as np
print(pd.Series([1,2,3]))
print(pd.Series({"a":1,"b":2}))
print(pd.Series(np.array([4,5,6])))

#49.create a datsframe from dict/list of dicts
data={"Name":["Kavya","Chintu"], "Age":[22,23]}
print(pd.DataFrame(data))

# 50) Check shape, index, columns, and data types of a DataFrame.
# df=pd.DataFrame(data)
# print(df.shape, df.index, df.columns, df.dtypes)

# 51) Select a single column from a DataFrame.
# print(df["Name"])

# 52) Select multiple columns.
# print(df[["Name","Age"]])

# 53) Select rows using iloc and loc.
# print(df.iloc[0])       # by index
# print(df.loc[0])        # by label

# 54) Read a CSV/Excel file into DataFrame.
# df=pd.read_csv("file.csv")
# df=pd.read_excel("file.xlsx")









    