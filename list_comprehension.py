# 1. List Comprehension

# A concise way to create lists in Python using a single line of code.

# Syntax
# [expression for item in iterable if condition]


# expression → operation or value to store in the list

# iterable → sequence (list, range, string, etc.) to loop through

# condition (optional) → filter elements

# Examples
# Example 1: Generate squares of numbers from 1 to 5
squares = [x*x for x in range(1, 6)]
print(squares)  

# Example 2: Get even numbers from 0 to 10
evens = [x for x in range(11) if x % 2 == 0]
print(evens)   

# Example 3: Convert words to uppercase
words = ["apple", "banana", "cherry"]
upper_words = [w.upper() for w in words]
print(upper_words)  


# Advantage: Makes code shorter and cleaner compared to loops.

# 2. Dictionary (dict)

# A dict in Python stores data in key-value pairs.

# Keys must be unique & immutable (string, number, tuple).

# Values can be any data type.

# Creating a Dictionary
# Method 1: Using curly braces
student = {"name": "Kavya", "age": 25, "course": "Python"}

# Method 2: Using dict() constructor
student2 = dict(name="Kavya", age=25, course="Python")

print(student)
# Output: {'name': 'Kavya', 'age': 25, 'course': 'Python'}

# Accessing and Updating
# Access by key
print(student["name"])   # Output: Kavya

# Using get() (avoids error if key not found)
print(student.get("age"))   # Output: 25
print(student.get("grade", "Not Assigned"))  # Output: Not Assigned

# Update value
student["age"] = 26

# Add new key-value pair
student["grade"] = "A"

print(student)
# Output: {'name': 'Kavya', 'age': 26, 'course': 'Python', 'grade': 'A'}

# Iterating Dictionary
# Loop through keys
for key in student:
    print(key, ":", student[key])

# Loop through items
for key, value in student.items():
    print(f"{key} -> {value}")


# Summary:

# List Comprehension → Short way to create lists from iterables.

# Dictionary → Stores data as key-value pairs.


# List Comprehension (More Examples)
# 1. Numbers with condition
# Get odd numbers from 1 to 10
odds = [x for x in range(1, 11) if x % 2 != 0]
print(odds)   

# 2. Nested Loop in List Comprehension
# Pairs of numbers
pairs = [(x, y) for x in [1, 2, 3] for y in [4, 5, 6]]
print(pairs)


# 3. Extract first letters of words
words = ["Python", "Java", "C++", "Go"]
first_letters = [w[0] for w in words]
print(first_letters)   

# 4. Flatten a 2D list
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [num for row in matrix for num in row]
print(flat)   

# Dictionary (More Examples)
# 1. Simple Dictionary
person = {"name": "Kavya", "age": 25, "city": "Hyderabad"}
print(person["city"])

# 2. Update and Delete
person["age"] = 26          # update
person["profession"] = "Engineer"  # add
del person["city"]          # delete

print(person)
# Output: {'name': 'Kavya', 'age': 26, 'profession': 'Engineer'}

# 3. Looping through a Dictionary
for k, v in person.items():
    print(k, ":", v)

# Output:
# name : Kavya
# age : 26
# profession : Engineer

# Dictionary Comprehension

# Just like list comprehension but creates a dict.
# Syntax:

# {key_expression: value_expression for item in iterable if condition}

# Examples
# 1. Squares of numbers
squares = {x: x*x for x in range(1, 6)}
print(squares)
# Output: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# 2. Filter dictionary
ages = {"Kavya": 25, "Ravi": 17, "Anu": 30}
adults = {k: v for k, v in ages.items() if v >= 18}
print(adults)
# Output: {'Kavya': 25, 'Anu': 30}

# 3. Swap keys and values
original = {"a": 1, "b": 2, "c": 3}
swapped = {v: k for k, v in original.items()}
print(swapped)
# Output: {1: 'a', 2: 'b', 3: 'c'}

# 4. Using functions inside dict comprehension
words = ["apple", "banana", "cherry"]
lengths = {w: len(w) for w in words}
print(lengths)
# Output: {'apple': 5, 'banana': 6, 'cherry': 6}