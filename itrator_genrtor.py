# Iterators in Python

# An iterator is an object that allows you to traverse (loop through) elements of a collection (like lists, tuples, etc.) one at a time.

# It implements two special methods:

# __iter__() → returns the iterator object itself.

# __next__() → returns the next item in the sequence. Raises StopIteration when no more elements are left.

# Example:

# A list (iterable)
numbers = [1, 2, 3]

# Get iterator using iter()
it = iter(numbers)

print(next(it))  # 1
print(next(it))  # 2
print(next(it))  # 3
# print(next(it))  # Error -> StopIteration


# for loop internally uses an iterator behind the scenes.

#  Generators in Python

# A generator is a special type of iterator that is created using:

# yield keyword inside a function OR

# generator expressions ((x for x in range(5))).

# They produce items one at a time and don’t store the whole sequence in memory → memory efficient.

# Example with yield:

def my_generator():
    yield 1
    yield 2
    yield 3

gen = my_generator()

print(next(gen))  # 1
print(next(gen))  # 2
print(next(gen))  # 3
# print(next(gen))  # StopIteration


# Example with generator expression:

squares = (x*x for x in range(5))
for num in squares:
    print(num)   # 0, 1, 4, 9, 16
    
    
# 1. Iterator over a Tuple
# Tuple
fruits = ("apple", "banana", "cherry")

# Get iterator
it = iter(fruits)

print(next(it))  # apple
print(next(it))  # banana
print(next(it))  # cherry

# 2. Iterator over a String
text = "Kavya"
it = iter(text)

print(next(it))  # K
print(next(it))  # a
print(next(it))  # v
print(next(it))  # y
print(next(it))  # a

# # 3. Iterator with while loop
# numbers = [10, 20, 30, 40]
# it = iter(numbers)

# while True:
#     try:
#         print(next(it))  # prints one by one
#     except StopIteration:
#         break

# # 4. Custom Iterator – Even Numbers
# class EvenNumbers:
#     def __init__(self, limit):
#         self.limit = limit
#         self.num = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         self.num += 2
#         if self.num > self.limit:
#             raise StopIteration
#         return self.num

# evens = EvenNumbers(10)
# for e in evens:
#     print(e)   # 2, 4, 6, 8, 10

# # 5. Custom Iterator – Fibonacci Series
# class Fibonacci:
#     def __init__(self, count):
#         self.count = count
#         self.n1, self.n2 = 0, 1
#         self.i = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.i >= self.count:
#             raise StopIteration
#         if self.i == 0:
#             self.i += 1
#             return self.n1
#         elif self.i == 1:
#             self.i += 1
#             return self.n2
#         else:
#             self.i += 1
#             self.n1, self.n2 = self.n2, self.n1 + self.n2
#             return self.n2

# fib = Fibonacci(7)
# for num in fib:
#     print(num)   # 0, 1, 1, 2, 3, 5, 8
    
    
    
#     # 1. Iterator Example (Custom Class)
# class CountDown:
#     def __init__(self, start):
#         self.start = start

#     def __iter__(self):  # returns the iterator object
#         return self

#     def __next__(self):  # logic for iteration
#         if self.start <= 0:
#             raise StopIteration
#         current = self.start
#         self.start -= 1
#         return current

# # Using the iterator
# cd = CountDown(5)
# for num in cd:
#     print(num)   # 5, 4, 3, 2, 1

# # 🔹 2. Generator Example (using yield)
# def countdown(n):
#     while n > 0:
#         yield n
#         n -= 1

# for num in countdown(5):
#     print(num)   # 5, 4, 3, 2, 1


# # Same logic as the class above, but much shorter!

# 3. Infinite Generator

# Generators can create infinite sequences (but you must control them with a loop).

def infinite_numbers():
    n = 1
    while True:
        yield n
        n += 1

gen = infinite_numbers()
for i in range(5):
    print(next(gen))   # 1, 2, 3, 4, 5

#  4. Generator Expression
# List comprehension vs generator expression
nums_list = [x*x for x in range(5)]   # list (stores all values)
nums_gen  = (x*x for x in range(5))   # generator (produces values on demand)

print(nums_list)   # [0, 1, 4, 9, 16]
print(next(nums_gen))  # 0
print(next(nums_gen))  # 1

# 🔹 5. Practical Example – File Reading with Generator
def read_file_line_by_line(file):
    with open(file, "r") as f:
        for line in f:
            yield line.strip()

# Usage
for line in read_file_line_by_line("sample.txt"):
    print(line)