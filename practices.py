#input: num1, num2
#output:sum

#processing num1+num2

#num1 = int(input())
#num2 = int(input())
#print("sum:" ,num1+num2)

#or

#num1 = int(input())
#num2 = int(input())
#print(f"sum:{num1+num2}")

#finding ht area of circle:

#radius = int(input())
#print("area of circle:" , 3.14*radius*radius)

#or
#radius = int(input())
#a = 3.14*(radius**2)
#print("Area of the circle:" ,a)
#or
#radius = int(input("give radius:"))
#print(f"Area of the circle:{a}") 

#solving quadratic equations:

#sample input: a=1,b=-3,c=2
#sample op: roots:(2.0,1.0)

#a= int(input("give a: "))
#b= int(input("give b: "))
#c= int(input("give c: "))

#root1 = 0
#root2 = 0
#d=(b**2)-4*a*c
#root1=(-b+ (d**(0.5)))/2*a
#root2=(-b - (d**(0.5)))/2*a

#print(f"roots:({root1},{root2})")

#swap the values of two variables without using a temporary variable

#sample input: a=10 and b=20
#sample op: after swappinf a=20 and b= 10

#a = int(input("give a: "))
#b = int(input("give b: "))

#temp = b
#b = a
#a = temp
#print(f"value of a is: {a}")
#print(f"value of b is: {b}")

 #or without using temp variable

#a = int(input("give a: "))
#b = int(input("give b: "))
#b = b+a
#a = b-a
#b = b-a
#print(f"value of a is: {a}")
#print(f"value of b is: {b}")


#converting temperature units:

#sample input: temperature_celsius = 30
#sample_output: temperature in fahrenheit:86.0
#temperature in kelvin: 303.5


#C = int(input("celsius: "))
#f = C*(9/5) +32
#k = 273+ C
#print(f"{f} , {k}")


#Basic currency converter
#sample input: amount_in_usd = 100
#exchange_rate_usd_to_eur = 0.85
#sample output: equivalent amount in eur: 85.0

#amount_in_usd = float(input("enter amount in USD: "))
#exchange_rate_usd_to_eur = float(input("enter exchange rate(1 usd to eur): "))
#amount_in_eur = amount_in_usd * exchange_rate_usd_to_eur
#print("equivalent amount in eur:", amount_in_eur)


#Conditional statements:

#w = input()
#if w == "sunny":
    #print("cricket")


#if-else statement:
#w=input()
#if w == "sunny":
    #print("cricket")
#else:
    #print("robort:")
#print("code ended here")


#if-elseif-else statement:

#w = input()
#if w == "sunny":
    #print("cricket")
#elif w == "rainy":
    #print("no cricket")
#else:
    #print("code ended here:")
    
    
#if-elif-elif(etc)_else can also execute

#nested if statements 

#weather = input()
#time_of_day = "night"
#if weather == "sunny":
    #if time_of_day == "day":
        #print("play cricket")
    #else:
        #print("dont play")
#elif weather == "rainy":
    #print("play with boat")
#elif weather == "snowy":
   #if time_of_day == "night":
       #print("play with teddy")
   #else:
       #print("play with another toy")
#else:
    #print("read story book")
    
    
    
#simple calculator program:(project)

#num1 = int(input("give first number: "))
#num2 = int(input("give second number: "))
#operator = input("give operation: ")

#if operator == "+":
    #print(f"addition of 2 numbers is {num1+num2}")
#elif operator == "-":
    #print(f"subtraction of 2 numbers is {num1-num2}")
#elif operator == "*":
    #print(f"multiplication of 2 numbers {num1*num2}")
#elif operator == "/":
    #print(f"division of 2 numbers is {num1/num2}")
#else:
    #print("invalid operator")
    
#strings: Data type used to represent textual data

#problems:

#1: write a program that takes a string input from the user counts the number of vowels (A,E,I,O,U) and their lowercase equivalents) in the string.
#sample input: "hello, world!"
#sample op: number of vowels:3

#s = "hello, world!"
#s2 = s.lower()
#a = s2.count('a')
#e = s2.count('e')
#i = s2.count('i')
#o = s2.count('o')
#u = s2.count('u')

#print(f"number of vowels:{a+e+i+o+u}")

#text = input("enter string: ")
#count = 0
#for ch in text:
    #if ch.lower() in "aeiou":
        #count += 1
        
#print("number of vowels:" , count)


#Grade Calculator:
#Create a program that takes the marks of the student in different subjects as input.Calculate the total marks and average, and the display the corresponding grade based on th avaerage
 
#sample input: Marks in Math:85
#Marks in science: 90
#Marks in English: 78

#Sample output:
#Total Marks:253
#Averege Marks: 84.33
#Grade :A 

#m = int(input("marks in maths: "))
#s = int(input("marks in science"))
#e = int(input("marks in english"))

#total_marks = m+s+e
#average_marks = total_marks/3
#grade = ""
#percentage = (total_marks/300)*100
#if percentage > 90:
    #grade = "A"
#elif percentage > 80 and percentage<=90:
    #grade = "B"
#elif percentage > 70 and percentage<=80: 
    #grade = "c"
#else: 
    #grade = "p"
#print(f"total_marks: {total_marks} \n average_marks: {average_marks} \n grade: {grade}")


#pallindrome:
#a = input("enter input: ")
#reverse = a[::-1]
#if reverse == a:
    #print("is a pallindrome.")
#else:
    #print("it is not a pallindrome.")  
    

#largest of 3 numbers:
#write a program that takes 3 numbers as input and finds the largest among them using decision-making statements.
#sample input: enter 3 numbers:15,8,21
#sample output: the largest number is 21


#a = input()
#x,y,z = a.split(",")

#num1 = int(x)
#num2 = int(y)
#num3 = int(z)

#if num1>num2:
    #print("greatest is num1")
#elif num2>num1:
    #print("greatest is num2")
#elif num3>num1:
    #print("greatest is num3")
#else:
    #print("invalid") 
    
    
    
#leap year checker:

#write a program that takes a year as input and checks if it is  a leap year or not.
#hint: A leap year is divisible by 4 ,except for years that are divisible by 100 but not divisible by 400.

#sample input: enter a year:2024
#sample op: it is a leap yr

#year = int(input())
#leap = False
#if year%100 ==0 and year%400 !=0:
    #leap = False
#elif year%4 == 0:
    #leap = True
#else:
    #leap = False
#print(leap)

#converting temperature units:

#sample input: temperature_celsius = 30
#sample_output: temperature in fahrenheit:86.0
#temperature in kelvin: 303.5


#a=input("enter first name:")               
#b=input("enter second name:")                   
#l=list(a)                                       
#l.reverse()                                     
#print(l)
#l=list(b)
#l.reverse()
#print(l)

#type casting : conversion
#a = 3.2
#b = int(a)
#print(b)


#Built a temperature converter program which allows the user to convert temperature between celsius,kelvin,fareinheit ,  sample input : temperature is 32 and units: K or F or C , temperature in fareinheit: 89.6F , temperature in kelvin: 305k give python code
"""
temp = float(input("give temperature: "))
unit = input("give units (C,K,F): ").upper()
if unit == "C":
    Celsius = temp
    kelvin = temp + 273.15
    fahrenheit = (temp* 9/5) + 32
elif unit == "K":
    kelvin = temp
    Celsius = temp - 273.15
    fahrenheit = (Celsius * 9/5) + 32
elif unit == "F":
    fahrenheit = temp
    Celsius = (temp - 32) * 5/9
    kelvin = Celsius + 273.15
else:
    print("invalid: ")
    exit()
    
print(f"\n temperature in celsius:{round(Celsius,2)}")
print(f"temperature in kelvin: {round(kelvin, 2)}")
print(f"temperature in fahrenheit: {round(fahrenheit, 2)}")

"""

"""
while loop;
candies = 10
while candies > 0:
    print("give candy")
    candies -= 1
"""
"""
###for loop:
candies = 10
for i in range(candies):
    print("candy")
"""

"""""
message = "hello, world"
for char in message:
    print(char) 
    
"""

#nested loop to generate a multiplication table from 1 to 5
"""
for i in range(1,6):
    for j in range(1,11):
        print(f"{i} * {j} = {i*j}")
"""


#Break:

"""
candies = 30
for i in range(candies):
    print("give candies")
    if candies - i == 5:
       print("only 5 candies left dont give")
       break
"""

#Continue:
"""
candies = 10
for i in range(candies):
    if candies - i ==5:
        print("only 5 candies left")
        continue
    print("giving a candy to a fresher)")

 """   
 
#print all the no. from 1 to N: sample ip, N=5   
"""
N = 5
for i in range(N):
    print(i)

#or    
n =int(input("give n value:"))
i = 1
while i <=n:
    print(i)
    i += 1
    
""" 

#even numbers:
""""
n = int(input("give n value: "))
i = 1
while i<=n:
    if i%2 == 0:
        print(i)
    i += 1
"""
 
"""  
#even:
i = 10
if i%2 == 0:
    print("even number")
    
"""
#multiplication table using for and while:
"""
n = int(input("enter a number: "))
i = 1
while i<=10: or for i in range(1,11):
    print(n*i)  or print(f" {n} x {i} = {n*i})
    i += 1
"""
#factorial of a number:
""""
n = int(input("give number:" ))
factorial = 1
while n>0:
    factorial = factorial * n
    n -=1
print(factorial)
"""


#function:
#block of organised,reusable code perform specific task_donet dividing a complex problem into smaller chunks males our program easy 
#to understand and reuse

"""
def sum(a,b):
    print(a+b)
sum(5,10)
"""
"""
def add(a,b):
    return a + b
result = add(3,2)
print(result)
"""

#positional arguments:

#These are the most commom type of arguments and are passed to a function based on their position.
#order of the arguments in the function call must match order of the parameters in the function definition.

"""
def add_num(a,b):
    return a+b
result = add_num(5,3)
print(result)
"""
#keyword arguments:

"""
def personal_info(name, age):
    print("Name:", name)
    print("Age:",age)
personal_info(age=30, name="john")
"""


#default arguments:
""""
def greet_user(name, greeting = "hello"):
    return greeting + "," + name + "!"
greeting1 = greet_user("Bob")
greeting2 = greet_user("Charlie" , "hi")
print(greeting1)
print(greeting2)
"""

#Find the sum of 2 numbers
#sample input: num1 = 5
# num2 = 10
##sample output: sum:15

"""
def ad(num1,num2):
    print(num1+num2)
ad(5,5)
"""

#Topics covered:
#input and output, variables, Arithmetic

#global scope:

#Variables defined outside of any function or block have a global scope.
#they can be accessed from anywhere in the progeam,uncluding inside function

"""
global_var = 10
def my_function():
    print(global_var)
my_function()
"""

"""
global_var = 10
def my_function():
    print(global_var)
print(global_var)
"""

#local scope
"""
def my_fun():
    local_var = 5
    print(local_var)
my_fun()
"""

#Recursion:(important)
#a function calls itself

# syntax:

"""
def recurse():
    ...
    
    recurse()
    ...
recurse()
"""

#factorial
#fibanocci series

#lambda:
#it is a small one line function
# lambda  argumrnts : expression

"""
add = lambda x,y: x+y
result = add(3,5)
print(result)

sub = lambda x,y: x-y
result = sub(5,3)
print(result)


square = lambda x: x** 2
result = square(4)
print(result)

"""
"""
a = int(input())
b = int(input())

def add2num(a,b):
    print(a+b)
add2num(a,b)
"""

# area of circle

"""
def area(r):
    circlearea = 3.14*r*r
    return circlearea
radius = 2
a = area(radius)
print(a)
"""

#solving quadratic equation
#sample input: a = 1, b = -3,c = 2
#sample output: rootd(2.0,1.0)

# roots.py code

#a,b,c


"""
a = int(input("give a: "))
b = int(input("give b: "))
c = int(input("give c: "))
#root1 = 0
#root2 = 0
d = (b**2)-4*a*c
root1 = (-b + (d**(0.5)))/2*a
root2 = (-b - (d**(0.5)))/2*a
print(f"roots:({root1},{root2})")
""


"""

"""
def calculate_quaequation(a,b,c):
    root1 = 0
    root2 = 0
    d = (b**2)-4*a*c
    root1 = (-b + (d**(0.5)))/2*a
    root2 = (-b - (d**(0.5)))/2*a
    print(f"Roots:({root1},{root2})")

x = int(input("give a: "))
y = int(input("give b: "))
z = int(input("give c: "))

calculate_quaequation(x,y,z)

#print(f"roots:({root1},{root2})")

    """
"""
def swap(a,b):
    b = b +a
    a = b-a
    b = b-a
    print(f"value of a is: {a}")
    print(f"value of b is: {b}")
swap(5,10)

"""

""""
#temp converter using function
def conv_tem():
    C = int(input("celsius: "))
    f = C*(9/5) +32
    k = 273+ C
    print(f"{f} , {k}")
conv_tem()
"""

# for key in my_dict:
      #print(key)
#for value in my_dict.values():
      #print(value)
#for key,value in my_dict.items():
      #print(key,value)


""""
d = {1: "A", 2:"B"}
for i in d.values():
    print(i)


d = {1: "A", 2: "B"}
for i in d.keys():
    print(i)


d = {1: "A", 2: "B"}
for i,j in d.items():
    print(i,j)

"""

"""
list = [1,2,3,4]
sum = 0
for i in list:
    sum += i
    print(sum)
"""

#find the maximum and minimum values in alist of numbers

#sample input: 15,20,1,2,50
#sample output: maximum = 50 and minimum = 1

# list = [15,20,1,2,50]
# print(max(list))
 
# print(min(list))

   
    

 
    
    
