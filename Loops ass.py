#write a program to print if number is positive or negative
# number = -5
# if number>0:
#     print("number is positive")
# else:
#     print("number is negative")
    
# #write a program to check if a number is even or odd

# x = 2
# if x %2 == 0:
#     print("number is even")
# else:
#     print("number is odd")
    
# #write a program to find the greatest between two numbers

# a = 10
# b = 20
# if a>b:
#     print("a is greatest number:")
# else:
#     print("b is greatest")

# #write a program to check if a number is divisible by 5 and 7

# number = 10
# if number %5  == 0 and number % 7==0:
#     print("f{number} is divisible by both 5 and 7")
# else:
#     print("f{number} is not divisible by both 5 and 7")

# ##program to check if a character is vowel or consonant
# a = input("enter character:")
# ch = a.lower()
# if ch.isalpha() and len(ch) == 1:
#     if ch in 'aeiou':
#         print(f"{ch} is a vowel")
#     else:
#         print("f{ch} is consonant")
# else:
#     print("please enter single alphabet character")
    
    
# #write a program to check if a number is greater than 100 or not
# x = int(input("enter a number:"))
# if x>100:
#     print("number is greater than 100")
# else:
#     print("number is not greater")
    
    
# #write a program if age is eligible to vote or not
# age = 19
# if age > 18:
#     print("eligible to vote")
# else:
#     print("not eligible")
    

# #write a program to check if a number is 3 digit Number

# num = int(input("enter a number:"))
# if (100 <= num <= 999) or (-999 <= num <= -100):
#     print(f"{num} is a three digit number")
# else:
#     print(f"{num} is not a three digit number")
    


#write a program to check if a number is equal to 100
# a = int(input("enter a number"))
# if a == 100:
#     print(f"{a} is equal to 100")
# else:
#     print(f"{a} is not equal to 100")
    

#for loop:

#print number from 1 to 10 using for loop

# for i in range(0,10):
#     print(i)
    
#print the square of number from 1 to n

# n = int(input("enter the value of n:"))
# for i in range(1,n+1):  #loops from 1 to n
#     print(f"square of {i} = {i ** 2}")
    
#print the multiplication table of a given number

# x = int(input("enter a number:"))   
# for i in range(1, 11):
#     print(f"{x} x {i} = {x * i}")

# for i in range(1,11):
#     for j in range(1,11):
#         print(f"{i} * {j} = {i * j}")


#calculate sum of first n natural numbers
# n = int(input("enter a value of n:"))
# #using the formula
# total = n* (n+1)//2
# print(f"sum of first {n} natural numbers is: {total}")

# n = int(input("enter the value of n"))
# total = 0 #variable to store the sum
# for i in range(1,n+1):
#     total += i #add each number to total
# print(f"sum of first natural numbers is: {total} ")

#count how many times the letter o appears in a string

# letter = input("enter letter")
# string = "wellcome to my world"
# count = 0
# for char in string:
#     if char == letter:
#         count +=1
# print(f"the count is: {count}")


#factorial of a number
# n = 9
# fact = 1 #initialize result
# for i in range(1,n+1):
#     fact *= i
#     print(f"factorial of {n} is : {fact}")
    
# n = int(input("enter a number:"))
# fact = 1
# if n<0:
#     print("factorial is not defined for negative numbers")
# else:
#     for i in range(1,n+1):
#         fact *= i
#         print(f"factorial of {n} is: {fact}")
    


#print all even numbers between 1 and 50

# for num in range(2,51,2):
#     print(num)
    
# for num in range(1,51):
#     if num % 2 == 0:
#         print(num)
    

#print the following patter using for
#  *
# **
# *

# for i in range(1,5):
#     if i % 2 != 0:
#         print("*")
#     else:
#         print("**")
        

#Print numbers from 10 to 1 in reverse order.

# for i in range(10,0,-1):
#     print(i)
    
# for i in reversed(range(1,11)):
#     print(i)
    
# i = 10
# while i >= 1:
#     print(i)
#     i -= 1

        
#print all numbers between 1 and 100 that are divisible by 3

# for i in range(0,100):
#     if i % 3 == 0:
#         print(i)
    

# for i in range(0,100,3):
#     print(i)


#while loop:

#print numbers from 1 to 10 using while loop

# i = 1  #initially starts with 1
# while i <= 10: #loop continues while i is less than or equal to 10
#     print(i) #print i and incremented it by 1 each time
#     i += 1


#print all even numbers from 1 to 20 using while

# i = 1
# while i <= 20:
#     if i %2 ==0:
#         print(i)
#     i += 1
    

#find the fact of a number

# n = 5
# fact = 1
# i = 1
# while  i <= n:
#     fact *= i
#     i += 1
# print(f"factorial of {n} is {fact}")

# #reverse a number using while loop
# num = 321  #original number
# rev = 0  #variable to store reversed number
# while num > 0: 
#     digit = num% 10
#     rev = rev * 10 + digit
#     num //= 10
# print(f"reversed number is: {rev}")

# First loop
# digit = num % 10 → 321 % 10 = 1 → last digit is 1

# rev = rev * 10 + digit → 0 * 10 + 1 = 1 → rev becomes 1

# num //= 10 → 321 // 10 = 32 → num becomes 32

# Second loop
# digit = 32 % 10 = 2 → last digit is 2

# rev = 1 * 10 + 2 = 12 → rev becomes 12

# num //= 10 → 32 // 10 = 3 → num becomes 3

# Third loop
# digit = 3 % 10 = 3 → last digit is 3

# rev = 12 * 10 + 3 = 123 → rev becomes 123

# num //= 10 → 3 // 10 = 0 → num becomes 0


#Keep asking the user to enter a number until they enter 0.

# n = int(input("enter a number"))  #first ask user for a number
# while n != 0:  #loop continues until n is 0
#     print(f"enter a number: {n}") #inside the loop, print the number and ask again
#     n =int(input("enter a number: "))
# print("you entered 0, program stopped")


#count the number of digit in a give num
# num = 9381
# count = 0
# while num>0:
#     num //= 10 #removes the last digit
#     count += 1 #increamnet
# print(f"number of digits: {count}")


# num = 9381
# count = 0
# for digit in str(num):  # Loop through each character in the string
#     count += 1
# print(f"Number of digits: {count}")



# Program to find sum of digits of a number
# num = int(input("Enter a number: "))
# total = 0

# while num > 0:
#     digit = num % 10       # Get last digit
#     total += digit         # Add digit to total
#     num //= 10             # Remove last digit

# print(f"Sum of digits: {total}")



#print numbers from 100 to 1 using while loop
# i = 100
# while i >= 1:
#     print(i)
#     i -= 1
    


#check a number is palindrome
# num = int(input("enter a number: "))
# original_num = num #stores original number
# rev = 0
# while num > 0:
#     digit = num % 10
#     rev = rev * 10 + digit
#     num //= 10
# if original_num == rev:
#     print("the number is a palindrome")
# else:
#     print("not palindrome")
    

# Example:
# If the user inputs 121:

# First iteration:

# digit = 1

# rev = 0 * 10 + 1 = 1

# num = 121 // 10 = 12

# Second iteration:

# digit = 12 % 10 = 2

# rev = 1 * 10 + 2 = 12

# num = 12 // 10 = 1

# Third iteration:

# digit = 1 % 10 = 1

# rev = 12 * 10 + 1 = 121

# num = 1 // 10 = 0 (loop ends)

# Since original_num (121) equals rev (121), the program prints:
# the number is a palindrome



#using for loop
# num = int(input("Enter a number: "))
# original_num = num      # Store the original number for later comparison
# rev = 0                 # Variable to build the reversed number

# # Find the number of digits by converting to string and getting its length
# num_digits = len(str(num))

# # Loop exactly num_digits times to reverse the number
# for _ in range(num_digits):
#     digit = num % 10           # 1. Extract the last digit of num
#     rev = rev * 10 + digit     # 2. Add the digit to the reversed number (shift left and add)
#     num //= 10                 # 3. Remove the last digit from num (integer division)

# # Compare the reversed number to the original
# if rev == original_num:
#     print("The number is a palindrome")
# else:
#     print("Not a palindrome")


import random

number_to_guess = random.randint(1, 100)  # Random number between 1 and 100
guess = None
attempts = 0

print("Welcome to the Guess-the-Number game!")
print("I have selected a number between 1 and 100.")

while guess != number_to_guess:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < number_to_guess:
        print("Too low! Try again.")
    elif guess > number_to_guess:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You guessed it right in {attempts} attempts.")


# The program randomly picks a number between 1 and 100.

# The player inputs guesses until they get it right.

# After each guess, the program tells the player if the guess is too low or too high.

# When the player guesses correctly, the game congratulates them and shows the number of attempts


#problem statements:



