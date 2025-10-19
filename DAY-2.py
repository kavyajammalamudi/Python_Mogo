# #for loop: for loop executes until the condition is true
# for i in range(10):
#     print(i)
    
# x=5
# for i in range(x):
#     print(i)
    
    
# for i in range(1,12,2):  # start, stop, step
#     print(i)
    

# for k in range(0,101,5):
#     print(k,k*2,k**2)
    

# n = int(input("enter a number:"))
# for i in range(1,12,2):
#     print(n,"*",i,"=",n*i)
    
    
# n = 2
# for i in range(1,11):
#     print(n,"*",i,"=",n*i)


# for i in range(1,11,1):
#   print(i, end='\t')   # \t tab space


# for i in range(1,11,1):
#     print(i,end='\n')
    
    
#  # print 1 to 10, except 5, 7 9
# # continus: continues for next iteration
# # statements between continue to end of the loop are not executed


# i = 0
# while(i<11):
#     i = i+1
#     if(i==5 or i==7 or i ==9):

#         continue
#     else:
#         print(i)
# print("end of loop") 


# # break: moves the control out of the loop
# # no more next iterations
# # print 1 to 10, once reaches 5, stop iterations

# i = 0
# while(i<11):
#     i = i+1
#     if(i==5):
#         break
#     else:
#         print(i) 

# #print 1 to 10
# i = 0
# while(i<11):
#     print(i)
#     i = i+1
    
    
# # infinite loop,
# # repeat loops continously, until condition is false

# # i = 1
# # while(True):
# #     print(i)
# #     i = i+1
    

# # print 1 to 10 using while loop
# # initial, condition and increment are in separate statement
# # until condition becomes false, loop repeat 


# i = 1   #initialisation
# while(i<11): #condition    
#     print(i) 
#     i = i+1  #increment
# print("end of the loop")


# # print 1 to 10 using for loop
# # initial, condition, increment are in single statement
# # if we know, how many times to repeat, use for loop


# for i in range(1,11,1):
#     print(i)
# print("end of the loop") 


# #Nested loop(loop withi loop)
# #print table 2 to 20

# for n in range(2,21,1):
#     print("Table number = ",n)
#     for i in range(1,11,1):
#         print(n,'*',i,'=',n*i)
        
        
# #only we want 5 table    
# n=5
# for i in range(1,11,1):
#     print(n,"*",i,'=',n*i)
    

# #code that takes only even numbers

# i=1
# for i in range(100):
#     if i%2 == 0:
#         print(i)

# #alternate numbers        
# for i in range(0,101,2):
#     print(i)
    
    
# for i in range(10):
#     if i==3:
#         break
# print(i)


# #1: write a program that takes a string input from the user counts the number of vowels (A,E,I,O,U) and their lowercase equivalents) in the string.
# #sample input: "hello, world!"
# #sample op: number of vowels:3



# vowels = "aeiouAEIOU"
# text = input("enter a string:")
# count = 0
# for ch in text:
#     if ch in vowels:
#         count += 1
# print("number of vowels:", count)


# word = "kavyasaketh".lower()
# for ch in word:
#     if ch in "aeiou":
#         print("vowel")
        


# #pallindrome:
# a = input("enter input: ")
# reverse = a[::-1]
# if reverse == a:
#     print("is a pallindrome.")
# else:
#     print("it is not a pallindrome.")
    

# #factorial    
# n = int(input("give number:" ))
# factorial = 1
# while n>0:
#     factorial = factorial * n
#     n -=1
# print(factorial) 


# Print Numbers 1 to 10
# Use a loop to print numbers from 1 to 10.

for i in range(1,11):
    print(i)
    
    
# Sum of First N Natural Numbers
# Take input n, and calculate the sum 1 + 2 + 3 + ... + n.

n = 5
total = 0
for i in range(1,n+1):
    total +=i
print("sum of first",n,"natural numbers is:", total)


# Factorial of a Number
# Input: 5 → Output: 120

n = int(input("enter a number:"))
fact = 1
for i in range(1,n+1):
    fact *=i
print("factorial of" , n, "is:",fact)



n = int(input("enter a number: "))
fact = 1
i =1
while i <= n:
    fact *= i
    i +=1
print("factorial of",n,"is:", fact)


# Print Even Numbers from 1 to 50
# Use a loop to print only even numbers between 1 and 50.

#
# i = 50
for i in range(1,51):
    if i%2 == 0:
        print("even numbers:", i)
        

# Count Digits in a Number
# Input: 12345

num = 4568
count = 0  #initialise count
while num != 0:  #use a loop to count digits
    num = num // 10 #remove the last digit
    count += 1 #increase the count
print("number of digits:", count)



# Reverse a Number
# Input: 1234 → Output: 4321
a =1234
rev = str(a)[::-1]
print("reversed:" , rev)


# Print Fibonacci Series up to N Terms
# Input: 5 → Output: 0, 1, 1, 2, 3

n = 10
a,b = 0,1
print("fibonacci series:")
for i in range(n):
    print(a,end= " ")  #print current term
    a,b = b, a+b       #update values for next term
    
    

    


    
























    
        
