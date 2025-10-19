#Type Casting:converting one data type to another data type

#integer type value:
x = int(1)   # x will be 1
y = int(2.8) # y will be 2
z = int("3") # z will be 3

#Float type value
x = float(1)     # x will be 1.0
y = float(2.8)   # y will be 2.8
z = float("3")   # z will be 3.0
w = float("4.2") # w will be 4.2

#String type value
x = str("s1") # x will be 's1'
y = str(2)    # y will be '2'
z = str(3.0)  # z will be '3.0'


#Conversions:
a = 3.14
b = int(a)
print(b)

a = 0
b = bool(a)
print(b)

a = 1
b = bool(a)
print(b)


a = 5
b = complex(a)
print(b)

a = [1,2,3]
b= tuple(a)
print(b)


a = {'a':1,'b':2}
b = list(a)
print(b)

#List:
#methods of list
a = [1,2,3]
a.copy()
print(a)

a= [1,2,3]
a.clear()
print(a)

a= [1,2,3]
a.append(4)
print(a)

a = [1,2,3]
a.remove(2)
print(a)

#Accessing the list items:
list1 = ["apple", "banana", "cherry"]
print(list1[1])

list2 = ["apple", "banana", "cherry"]
print(list2[-1])


list3 = ["a", "b", "c", "d", "e", "f", "g"]
print(list3[2:5])

list4 =  ["a", "b", "c", "d", "e", "f", "g"]
print(list4[:4])

list =  ["a", "b", "c", "d", "e", "f", "g"]
print(list[2:])

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[-4:-1])

#tuple:
#methods of tuple

tuple = ('a','e','i','o','u','a','e','e')
x = tuple.count('e')
print(x)

tuple = (1,2,3,4)
a = tuple.index(3)
print(a)

#set:
set = {20,30,40}
set.add(60)
print(set)

fruits = {"apple", "banana", "cherry"}
fruits.pop()
print(fruits)

fruits =  {"apple", "banana", "cherry"}
fruits.remove('apple')
print(fruits)

x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
x.update(y)
print(x)

""""
mydict = {'x': 5, 'y': 10}

# Ensure 'list' is not redefined before this
keys = list(mydict.keys())
values = list(mydict.values())

print("Keys:", keys)
print("Values:", values)

"""



mydict = {'a':1,'b':2}
mydict.pop('b')
print(mydict)

mydict = {'a':1,'b':2}
x = mydict.keys()
print(x)

mydict = {'a':1,'b':2}
x = mydict.values()
print(x)


#operators:
a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)

print("\nAssignment Operators:")
x = 5
print("Initial x:", x)
x += 3
print("x += 3:", x)
x -= 2
print("x -= 2:", x)
#x *= 2
#print("x *= 2:", x)
x **= 3
print("x **= 3:", x)

