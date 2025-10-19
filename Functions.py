#what is Function in pyhton?
# Functions are reusable blocks of code that perform a specific task.
# They help in organizing code, making it more readable and maintainable.
# Functions can take inputs (arguments) and return outputs (results).
# Functions can be defined using the `def` keyword, followed by the function name and parentheses.
# Functions can also have default parameters, allowing for more flexible usage.
# Functions can be nested, meaning one function can call another function.
# Functions can be used to encapsulate logic, making it easier to test and debug.
# Functions can be used to create modular code, allowing for better organization and separation of concerns.
# Functions can be used to implement algorithms, making it easier to understand and maintain complex logic.
# Functions can be used to create reusable components, reducing code duplication and improving maintainability.


#syntax of function
# def function_name(parameters):
#     # code block #explains what the function does
#     return result or value # optional return statement

#types of functions
# 1. Built-in Functions: These are functions that are already defined in Python, such as `print()`, `len()`, and `range()`.
# 2. User-defined Functions: These are functions that you create to perform specific tasks in your code.
# 3. Lambda Functions: These are anonymous functions defined using the `lambda` keyword, often used for short, throwaway functions.
# 4. Recursive Functions: These are functions that call themselves to solve a problem, often used in algorithms like factorial or Fibonacci sequence.

#Types of functions in python:
#1.Built-in-function
#python already provides many functions
#example: print(len("hello"))
# max(10,20,30) #returns the maximum value
# min(10,20,30) #returns the minimum value
# sum(10,20,30) #returns the sum of the values
# abs(-10) #returns the absolute value

#2.User defined function
# A user-defined function is a function that you create to perform a specific task.
def greet():
    print("Hello, welcome to Python functions!")
# Calling the user-defined function
greet()


#3.Functions with paramenters:
def add_numbers(a,b):
    """This function adds two numbers and returns the result."""
    return a + b
# Calling the function with arguments
result = add_numbers(5, 10)
print("The sum is:", result)

#or
def greet(name):
   """This function greets the user with their name."""
   print(f"Hello, {name}!") or print(f"hello {name},welcome!")
greet("Alice")

#4.functions with return values:
def multiply(a, b):
    """This function multiplies two numbers and returns the result."""
    return a * b
# Calling the function and storing the result
result = multiply(4, 5)
print("The product is:", result)


#5.Types of Arguments:
#   a. Positional Arguments: These are arguments that are passed to a function in the order they are defined.
def student(name,age):
    print(f"name: {name}, Age: {age}")
student("Alice", 20)  # Positional arguments

#   b. Keyword Arguments: These are arguments that are passed to a function using the parameter name.
def student(name, age):
    print(f"name: {name}, Age: {age}")
student(age=25, name="kavya")  # Keyword arguments

#c.Default arguments: These are arguments that have a default value if not provided.
def student(name, age=18):
    print(f"name: {name}, Age: {age}")
student("Bob")  # Default age is used
student("Charlie", 22)  # Custom age is provided


#   d. Variable-length Arguments: These allow you to pass a variable number of arguments to a function.
def student(*args):
    print("Student names:", args)
student("Alice", "Bob", "Charlie")  # Variable-length arguments

#or def add_numbers(*args):
def add_numbers(*args):
    """This function adds any number of numbers and returns the result."""
    return sum(args)
# Calling the function with multiple arguments
result = add_numbers(1, 2, 3, 4, 5)
print("The sum of numbers is:", result)

#   e. Keyword Variable-length Arguments: These allow you to pass a variable number of keyword arguments to a function.
def student(**kwargs):
    """This function prints student details using keyword arguments."""
    for key, value in kwargs.items():
        print(f"{key}: {value}")
student(name="Alice", age=20, grade="A")  # Keyword variable-length arguments

#Scope of variables:
#   a. Local Scope: Variables defined inside a function are local to that function and cannot be accessed outside.
def local_scope_example():
    local_var = "I am local"
    print(local_var)
local_scope_example()

#or
def local_variable():
    local_var = "I am a local variable"
    print(local_var)
# Calling the function to see the local variable
local_variable()


#b. Global Scope: Variables defined outside any function are global and can be accessed anywhere in the code.
global_var = "I am global"
def global_scope_example():
    print(global_var)
global_scope_example()

#or
x = 10
def test():
    x = 5 #local
    print("Inside function, x =", x)  # This will print the local variable
test()
print("Outside function, x =", x)  # This will print the global variable

#Lambda function:
# A lambda function is a small anonymous function defined using the `lambda` keyword.
# It can take any number of arguments but can only have one expression.
# Lambda functions are often used for short, throwaway functions.
add = lambda x, y: x + y
print("The sum is:", add(3, 5))

square = lambda x:x*x
print("The square of 5 is:", square(5))


#Functions are first-class objects:
# In Python, functions are first-class objects, meaning they can be passed as arguments, returned from other functions, and assigned to variables.
# This allows for higher-order functions and functional programming techniques.
def greet(name):
    return f"Hello {name}"

say = greet   # assigning function to another variable
print(say("Kavya"))


#Explanation:
#def greet(name): ... → defines a function.
#So greet is a function object.

# say = greet

# Here you are not calling greet (no parentheses).

# Instead, you are saying: “Hey, let say also point to the same function as greet.”

# Now say behaves exactly like greet.

# say("Kavya") calls the function → "Hello Kavya"


#Nested functions:
# A nested function is a function defined inside another function. It can access variables from the enclosing function's scope.
def outer_function():
    def inner_function():
      inner_function()  # Calling the inner function
    print("This is the inner function.")
outer_function()  # Calling the outer function 
print("This is the outer function.")

#def outer_function(name):
#     def inner_function():
#         print(f"Hello {name}, this is the inner function speaking!")

#     inner_function()

# outer_function("Kavya")


#Recursion function:
# A recursive function is a function that calls itself to solve a problem.
def factorial(n):
    """This function calculates the factorial of a number using recursion."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
# Calling the recursive function
result = factorial(5)
print("The factorial of 5 is:", result)

#fibonacci series using recursion:
def fibonacci(n):
    """This function returns the nth Fibonacci number using recursion."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
# Calling the recursive function
n = 10
print(f"The {n}th Fibonacci number is:", fibonacci(n))


#sum of natural numbers using recursion:
def sum_of_natural_numbers(n):
    """This function calculates the sum of first n natural numbers using recursion."""
    if n <= 0:
        return 0
    else:
        return n + sum_of_natural_numbers(n - 1)
# Calling the recursive function
n = 5
print(f"The sum of first {n} natural numbers is:", sum_of_natural_numbers(n))


#map(),filter() and reduce() functions:
# The `map()` function applies a given function to all items in an iterable (like a list) and returns a map object (which can be converted to a list).
numbers = [1,2,3,4,5]
squares = list(map(lambda x: x**2 , numbers))
print(squares) # Output: [1, 4, 9, 16, 25]

# The `filter()` function filters items in an iterable based on a given function and returns a filter object (which can be converted to a list).
numbers = [10, 15, 20, 25, 30]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # Output: [10, 20, 30]

# The `reduce()` function from the `functools` module applies a rolling computation to sequential pairs of values in an iterable.
from functools import reduce
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print(product)  # Output: 120 (1*2*3*4*5)



#single argument:

def a(n):
    print("the number is",n)
a(5) # Output: the number 5

#or
def a(name):
    print("the name is",name)
a("kavya") 

#or
def greet(name = "world"):
    print("hello", name)
greet()
greet("divya") 

#*args
def add(*arg):
    sum = 0
    for num in arg:
        sum += num
    return sum
print("sum:", add(1, 2, 3, 4, 5))  # Output: sum: 15

#keyword arguments: kwargs use dto execute multiple arguments
def greet(name,message):
    print('hello'+','+ name+ message)
greet(name="kavya", message=" welcome to python functions!")  # Output: hello kavya welcome to python functions!

#write a python program for addition ,sub,mul,div of 2 numbers


def calculator(a, b, operation):
    if operation == 'add':
        return a + b
    elif operation == 'subtract':
        return a - b
    elif operation == 'multiply':
        return a * b
    elif operation == 'divide':
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero is not allowed."
    else:
        return "Error: Invalid operation. Please choose 'add', 'subtract', 'multiply', or 'divide'."
# Example usage
result_add = calculator(10, 5, 'add')
result_subtract = calculator(10, 5, 'subtract')
result_multiply = calculator(10, 5, 'multiply')
result_divide = calculator(10, 5, 'divide')
print("Addition:", result_add)        # Output: Addition: 15
print("Subtraction:", result_subtract)
print("Multiplication:", result_multiply)  # Output: Multiplication: 50
print("Division:", result_divide)      # Output: Division: 2.0  

#or

# def add(a,b):
#     return a+b
# def subtract(a,b):
#     return a-b
# def multiply(a,b):
#     return a*b
# def divide(a,b):
#     if b != 0:
#         return a/b
#     else:
#         return "Error: Division by zero is not allowed."
# print("Addition:", add(10, 10))        # Output: Addition: 15
# print("Subtraction:", subtract(10, 5))
# print("Multiplication:", multiply(10, 5))  # Output: Multiplication: 50
# print("Division:", divide(10, 5))

#write a code to takes only even numbers from range 1 to 100 using function:

def even_numbers():
    i = 1
    for i in range(100):
        if i%2 ==0:
            print(i)
even_numbers()  # Output: Prints all even numbers from 0 to 98

#or
def even_numbers_in_range(start, end):
    """This function returns a list of even numbers in a given range."""
    even_numbers = []
    for num in range(start, end + 1):
        if num % 2 == 0:
            even_numbers.append(num)
    return even_numbers
# Example usage
even_nums = even_numbers_in_range(1, 100)
print("Even numbers from 1 to 100:", even_nums)  # Output: Even numbers from 1 to 100: [2, 4, 6, ..., 98, 100]


#code to print alternate numbers using functions
def alternate_numbers():
    for i in range(1, 101, 2):  # Start from 1, go up to 100, step by 2
        print(i)
alternate_numbers()  # Output: Prints all odd numbers from 1 to 99

#code to print highest number using functions:

# def greatest_numbers():
#     num1 = int(input("enter a number: "))
#     num2 = int(input("enter another number: "))
#     num3 = int(input("enter a third number: "))
#     if num1 >= num2 and num1 >= num3:
#         print("The greatest number is:", num1)
#     elif num2 >= num1 and num2 >= num3:
#         print("The greatest number is:", num2)
#     else:
#         print("The greatest number is:", num3)
#greatest_numbers()  # Output: Prompts user for three numbers and prints the greatest one


#python code to check the password strengtyg?

def user_password():
    password = input("Enter your password: ")
    if len(password) <8:
        print("Password is too short. It must be at least 8 characters long")
    elif 8<= len(password) < 10:
        print("Password is of medium strength.")
    elif len(password) >=10 and any(char.isupper() for char in password) and any(char.islower() for char in password) and any(char.isdigit() for char in password) and any(char in "!@#$%^&*() -_+={}[]|:;\"'<>,.?/" for char in password):
        print("Password is strong.")
    else:
        print("Password is weak. It must contain at least one uppercase letter, one lowercase letter, one digit, and one special character.")
# Example usage
user_password()  # Output: Prompts user for a password and checks its strength


#Probelem statements:
#check if a number is prime or not using function #heere prime number is nothing but a number which is only divisible by 1 and itself(i.e,2,3,5,7,11,13,17,19...)
def is_prime(n):
    if n<2: #0,1 are not prime
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i ==0:
            return False
    return True
print(is_prime(11))
print(is_prime(15))

#find factorial using recursion
def factorial(n):
    if n==0 or n==1:
        return 1
    return n*factorial(n-1) #recursive call
print(factorial(5))

#fibonacci series using recursion
def fibonnaci(n):
    seq = [0,1]
    while len(seq) < n: #here len(seq) is used to find the length of the sequence
        seq.append(seq[-1]+seq[-2]) #this line appends the sum of the last two elements in the sequence to the end of the sequence
    return seq[:n] #this line returns the first n elements of the sequence
print(fibonnaci(7))

#or
def fibonnacci(n):
    if n <=0:
        return []
    elif n==1:
        return [0]
    elif n==2:
        return [0,1]
    else:
        seq = fibonnacci(n-1)
        seq.append(seq[-1]+seq[-2])
        return seq
print(fibonnacci(7))
#or
def fibonacci(n):
    """This function returns the nth Fibonacci number using recursion."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
# Calling the recursive function
n = 10
print(f"The {n}th Fibonacci number is:", fibonacci(n))

#reverse a string using function
def reverse_string(s):
    return s[::-1]
print(reverse_string("hello"))
#check if a string is palindrome or not using function
def palindrome(s):
    return s==s[::-1]
print(palindrome("madam"))
print(palindrome("hello"))

#find GCD(Greatest common Divisor) of two numbers using function
def gcd(a,b):
    while b: #while b is not zero
        a,b = b, a%b #here a%b is the remainder when a is divided by b and then we assign b to a and a%b to b
        return a
print(gcd(48,18))

#find LCM(Lowest common multiple) of two numbers using function
def lcm(a,b):
    return abs(a*b)//gcd(a,b) #here abs(a*b) is the absolute value of a*b and // is the floor division operator
print(lcm(4,5))

#using default arguments:
def greet(name="guest"):
    return f"hello,{name}!"
print(greet()) # Output: hello, guest!
print(greet("kavya")) # Output: hello, kavya!


#using *args
def sum(*args):
    return sum(args) #this line returns the sum of all the arguments passed to the function
print(sum(1,2,3,4,5)) # Output: 15

#using **kwargs
def student_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
student_details(name="kavya", age=22, course="python")

#find maximum of 3 numbers using function
def maximum(a,b,c):
    return max(a,b,c)
print(maximum(10,20,15)) # Output: 20
#find minimum of 3 numbers using function
def minimum(a,b,c):
    return min(a,b,c)
print(minimum(10,20,15)) # Output: 10
#find average of 3 numbers using function
def average(a,b,c):
    return (a+b+c)/3
print(average(10,20,30)) # Output: 20.0
#find square of a number using function
def square(n):
    return n**2
print(square(5)) # Output: 25
#find cube of a number using function
def cube(n):
    return n**3
print(cube(3)) # Output: 27

#check if a number is even or odd using function
def even_odd(n):
    if n%2 ==0:
        return "even"
    else:
        return "odd"    
print(even_odd(4)) # Output: even
print(even_odd(5)) # Output: odd


#Armstrong numbers nothing but the sum of the cubes of the digits is equal to the number itself(i.e,153=1^3+5^3+3^3=153,370=3^3+7^3+0^3=370,371=3^3+7^3+1^3=371,407=4^3+0^3+7^3=407)
def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return n==sum(int(digit)**power for digit in digits) #this line returns True if the number is equal to the sum of the cubes of its digits ,int(digit) is used to convert the digit from string to integer ,power is used to find the number of digits in the number ,for digit in digits is used to iterate through each digit in the number
print(is_armstrong(153)) # Output: True
print(is_armstrong(123)) # Output: False
print(is_armstrong(370)) # Output: True










  

            