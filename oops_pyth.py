
# 1. What is Object-Oriented Programming (OOPs)?
# # Object-Oriented Programming (OOPs) is a programming style where we organize
# # data (variables) and behavior (functions) into reusable units called CLASSES and OBJECTS.
# # It helps in making code modular, reusable, scalable, and easier to manage.

# # Main Features of OOPs:
# # Encapsulation → Wrapping data and methods together in one unit (class).
# # Abstraction   → Hiding unnecessary details, showing only essential features.
# # Inheritance   → One class can reuse properties & methods of another class.
# # Polymorphism  → Same function/method name behaves differently depending on context.

# 2. What is a Class and an Object in Python?
# # A Class is a blueprint/template for creating objects.
# # An Object is an instance of a class. Each object has its own data.

# Defining a class named Car
# class Car:
#     # 'brand' is a class variable (shared by all objects of this class)
#     brand = "Toyota"

# # Creating objects (instances) of the class
# car1 = Car()   # Object 1 created → car1
# car2 = Car()   # Object 2 created → car2

# # Accessing the class variable 'brand' using object car1
# print(car1.brand)   # Output → Toyota

# # Accessing the same class variable using object car2
# print(car2.brand)   # Output → Toyota


# # Explanation: Both car1 and car2 share the same value "Toyota" for brand because it’s a class variable.

# # 3) What are Instance Variables?
# # # Instance variables → Unique to each object.
# # # They are defined inside methods using 'self'.

# # # Defining a class Student
# class Student:
#     # Method to set instance variables
#     def set_details(self, name, age, marks):
#         # 'self.name' → creates an instance variable for each object
#         self.name = name   
#         self.age = age      
#         self.marks = marks  

# # Creating objects of Student class
# s1 = Student()   # Object s1 created
# s2 = Student()   # Object s2 created

# # Assigning instance variables using the method set_details
# s1.set_details("John", 15, 90)     # s1 gets unique values
# s2.set_details("Antony", 10, 85)   # s2 gets different values

# # Accessing instance variables
# print(s1.name, s1.age, s1.marks)   # Output → John 15 90
# print(s2.name, s2.age, s2.marks)   # Output → Antony 10 85



class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def set_details(self):
        print(f"student name: {self.name}, student age: {self.age}")
s1 = Student("kavya","25")
s2 = Student("chintu","30")
s1.set_details()


# # Explanation: Each object (s1, s2) has its own copy of name, age, and marks.

# # 4) What are Instance Methods in Python?
# # # Instance methods → Functions inside a class that work with instance variables.
# # # They always take 'self' as the first parameter.

# # # Defining Student class
# class Student:
#     # Method to assign instance variables
#     def set_details(self, name, age, marks):
#         self.name = name    # Assign name
#         self.age = age      # Assign age
#         self.marks = marks  # Assign marks
    
#     # Instance method to display details of a student
#     def display(self):
#         print("Name:", self.name, "| Age:", self.age, "| Marks:", self.marks)
        

# # Creating two Student objects
# s1 = Student()
# s2 = Student()

# # Assigning values using set_details()
# s1.set_details("Ram", 22, 90)
# s2.set_details("Krish", 21, 85)

# # Calling instance method display() for each object
# s1.display()   # Output → Name: Ram | Age: 22 | Marks: 90
# s2.display()   # Output → Name: Krish | Age: 21 | Marks: 85


# # Explanation: display() prints different values for each object because each object has unique instance variables.

# # 5) Difference between Class Variables and Instance Variables
# # # Class Variable → Shared by ALL objects (declared inside the class).
# # # Instance Variable → Unique for EACH object (declared using 'self' inside methods).

# # # Defining Student class
# class Student:
#     # Class Variable (shared by all objects)
#     school_name = "ABC School"
    
#     # Method to create instance variables
#     def set_details(self, name, age):
#         self.name = name   # Instance variable unique to object
#         self.age = age     # Instance variable unique to object

# # Creating two objects of Student class
# s1 = Student()   # Object s1 created
# s2 = Student()   # Object s2 created

# # Setting instance variables for both objects
# s1.set_details("Sita", 22)
# s2.set_details("Radha", 21)

# # Accessing class variable
# print("Class Variable:", Student.school_name)  
# # Output → Class Variable: ABC School
# # (Notice: accessed using class name)

# # Accessing instance and class variables using objects
# print("Object 1:", s1.name, s1.age, "| School:", s1.school_name)
# # Output → Object 1: Sita 22 | School: ABC School

# print("Object 2:", s2.name, s2.age, "| School:", s2.school_name)
# # Output → Object 2: Radha 21 | School: ABC School


# # Explanation:

# # school_name is common (class variable) → same value for all objects.

# # name and age are different for each object (instance variables).

# # 'self' refers to the current object, allowing access to its instance variables.




# # 1. Create a Student class with data members name, roll_no, and marks. Write a program to create an object of Student and print the data members.
# # Defining a class Student
# class Student:
#     # Method to set data members (instance variables)
#     def set_details(self, name, roll_no, marks):
#         self.name = name
                 
#         self.roll_no = roll_no   
#         self.marks = marks      

# # Creating an object
# s1 = Student()

# # Setting data members using method
# s1.set_details("Kavya", 101, 95)

# # Printing data members
# print("Name:", s1.name)      
# print("Roll No:", s1.roll_no) 
# print("Marks:", s1.marks)    


# # 2. Add a method display() in the Student class (without parameters) that prints student details. Create an object and call the method.
# class Student:
#     # Method to set data members
#     def set_details(self, name, roll_no, marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.marks = marks
    
#     # Method to display student details
#     def display(self):
#         print("Name:", self.name, "| Roll No:", self.roll_no, "| Marks:", self.marks)

# # Creating object
# s1 = Student()

# # Setting details
# s1.set_details("Anu", 102, 88)

# # Calling display method
# s1.display()  

# # 3. Create an Employee class with data members emp_id, name, and salary. Add a method update_salary(new_salary) with parameters to update the salary. Demonstrate its use.
# class Employee:
#     # Method to set data members
#     def set_details(self, emp_id, name, salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.salary = salary

#     # Method to update salary
#     def update_salary(self, new_salary):
#         self.salary = new_salary   

# # Creating object
# e1 = Employee()

# # Setting details
# e1.set_details(201, "Rahul", 30000)

# # Printing old salary
# print("Old Salary:", e1.salary)   

# # Updating salary
# e1.update_salary(40000)

# # Printing updated salary
# print("Updated Salary:", e1.salary) 


# # 4. Write a Student class with a constructor __init__() that accepts name, roll_no, marks as arguments. Create two student objects using the constructor and display their details.
# class Student:
#     def __init__(self, name, roll_no, marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.marks = marks

#     def display(self):
#         # 1. Normal Printing (print one by one)
     
#         print("Name:", self.name)
#         print("Roll No:", self.roll_no)
#         print("Marks:", self.marks)

#         # 2. Using str.format()
       
#         print("Name: {}".format(self.name))
#         print("Roll No: {}".format(self.roll_no))
#         print("Marks: {}".format(self.marks))

#         # 3. Using f-string (Recommended)
       
#         print(f"Name: {self.name}")
#         print(f"Roll No: {self.roll_no}")
#         print(f"Marks: {self.marks}")


# # Creating two student objects
# s1 = Student("Kiran", 103, 92)
# s2 = Student("Latha", 104, 85)

# # Displaying details of both objects
# s1.display()
# s2.display()


# # 5. Create an Employee class and perform the following:

# # Add a new data member department after object creation.

# # Update the salary.

# # Modify the name.

# # Delete the department.

# class Employee:
#     def __init__(self, emp_id, name, salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.salary = salary

# # Creating object
# e1 = Employee(301, "Varun", 25000)

# # 1) Adding new data member 'department'
# e1.department = "IT"
# print("Department Added:", e1.department)  

# # 2) Updating salary
# e1.salary = 28000
# print("Updated Salary:", e1.salary)        

# # 3) Modifying name
# e1.name = "Varun Kumar"
# print("Updated Name:", e1.name)           

# # 4) Deleting department
# del e1.department
# # print(e1.department)  # This will give error because 'department' no longer exists

# #6. Define a class variable company_name = "ABC Pvt Ltd" in the Employee class. Create two employee objects, print their company name, then change the company name using the class and show that the change reflects for all objects.
# class Employee:
#     # Class variable (shared by all objects)
#     company_name = "ABC Pvt Ltd"
    
#     def __init__(self, emp_id, name):
#         self.emp_id = emp_id
#         self.name = name

# # Creating two objects
# e1 = Employee(401, "Ramesh")
# e2 = Employee(402, "Suresh")

# # Printing company name from both objects
# print("Employee 1 Company:", e1.company_name) 
# print("Employee 2 Company:", e2.company_name)  

# # Changing class variable using class name
# Employee.company_name = "XYZ Pvt Ltd"

# # Printing again to check if change reflects
# print("After Change:")
# print("Employee 1 Company:", e1.company_name)  
# print("Employee 2 Company:", e2.company_name)  



# #19-09-2025


# #special methods
# #string method is used for returning the string representation of the object
# #init method used for initializing the objects
# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

#     def __str__(self):
#         return f"Name: {self.name}, Age: {self.age}, Marks: {self.marks}"
# s1 = Student("John", 15, 90)
# print(s1)  # Output: Name: John, Age: 15, Marks: 90

# #repr(self): official string representation of the object
# #should return a string that will evalu() to recreate the object ,its used by repr()

# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

#     def __repr__(self):
#         return f"Student('{self.name}', {self.age}, {self.marks})"
# s1 = Student("John", 15, 90)
# print(repr(s1))  # Output: Student('John', 15, 90)


# #len(self) method: defines the behaviour for the len() function

# class Myclass:
#     def __init__(self, items):
#         self.items = items

#     def __len__(self):
#         return len(self.items)
# obj = Myclass([1, 2, 3, 4, 5])
# print(len(obj))  # Output: 5

# #add (self,other): addition operator or sub,mul,div,power,cube
# #purpose is to define custom behaviour for arithmetic operations

# class Myclass:
#     def __init__(self, value):  #withparameter value a
#         self.value = value

#     def __add__(self, other):  #with parameters other b
#         return Myclass(self.value + other.value)

# obj1 = Myclass(5)
# obj2 = Myclass(10)
# obj3 = obj1 + obj2
# print(obj3.value)  # Output: 15


# #sub(self,other)
# class Myclass:
#     def __init__(self, value):  #withparameter value a
#         self.value = value

#     def __sub__(self, other):  #with parameters other b
#         return Myclass(self.value - other.value)
# obj1 = Myclass(10)
# obj2 = Myclass(5)
# obj3 = obj1 - obj2
# print(obj3.value)  # Output: 5

# #mul(self,other)
# class Myclass:
#     def __init__(self, value):  #withparameter value a
#         self.value = value

#     def __mul__(self, other):  #with parameters other b
#         return Myclass(self.value * other.value)
# obj1 = Myclass(5)
# obj2 = Myclass(10)
# obj3 = obj1 * obj2
# print(obj3.value)  # Output: 50

# #div(self,other)
# class Myclass:
#     def __init__(self, value):  #withparameter value a
#         self.value = value

#     def __truediv__(self, other):  #with parameters other b
#         return Myclass(self.value / other.value)
# obj1 = Myclass(10)
# obj2 = Myclass(5)
# obj3 = obj1 / obj2
# print(obj3.value)  # Output: 2.0

# #cube(self,other)
# class Myclass:
#     def __init__(self, value):  #withparameter value a
#         self.value = value

#     def __pow__(self, power):  #with parameters other b
#         return Myclass(self.value ** power)
# obj1 = Myclass(2)
# obj2 = obj1 ** 3
# print(obj2.value)  # Output: 8

# #eq(self,other):equality operator
# class Myclass:
#     def __init__(self, value):  #withparameter value a
#         self.value = value

#     def __eq__(self, other):  #with parameters other b
#         return self.value == other.value
# obj1 = Myclass(5)
# obj2 = Myclass(5)
# obj3 = Myclass(10)
# print(obj1 == obj2)  # Output: True
# print(obj1 == obj3)  # Output: False

# #getitem(self,key):used for indexing and slicing
# class Myclass:
#     def __init__(self, items):
#         self.items = items

#     def __getitem__(self, index):
#         return self.items[index]
# obj = Myclass([10, 20, 30, 40, 50])
# print(obj[2])  # Output: 30

# #setitem(self,key,value):used for setting value at specific index
# class Myclass:
#     def __init__(self, items):
#         self.items = items

#     def __setitem__(self, index, value):
#         self.items[index] = value
# obj = Myclass([10, 20, 30, 40, 50])
# obj[2] = 99
# print(obj.items)  # Output: [10, 20, 99, 40, 50]

# #del(self,key):used for deleting item at specific index.(destructor)
# class Myclass:
#     def __init__(self, items):
#         self.items = items

#     def __delitem__(self, index):
#         del self.items[index]
# obj = Myclass([10, 20, 30, 40, 50])
# del obj[2]
# print(obj.items)  # Output: [10, 20, 40, 50]

# #anothe for del

# class Students:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

#     def __del__(self):
#         print(f"Object with name {self.name}")
#         print(f" student age: {self.age}")
#         print(" student marks:", {self.marks})

# s1 = Students("John", 15, 90)
# del s1  # Output: Object with name John student age: 15  student marks
# del s1.age

# #call(self,other): makes an object callable like a function  #scaler calculations also used this call method
# class Myclass:  
#     def __init__(self, value):
#         self.value = value

#     def __call__(self, increment):
#         self.value += increment
#         return self.value
# obj = Myclass(10)
# print(obj(5))  # Output: 15
# print(obj(10)) # Output: 25

# #contains(self,item):membership operator
# class Myclass:
#     def __init__(self, items):
#         self.items = items

#     def __contains__(self, item):
#         return item in self.items
# obj = Myclass([1, 2, 3, 4, 5])
# print(3 in obj)  # Output: True
# print(6 in obj)  # Output: False
# print(6 not in obj)  # Output: True

# #iter(self):returns an iterator object
# #it allows your object to be iterated over in a for loop--like a list
# ##iter(self) should return an iterator object that defines the __next__() method

# class Myclass:
#     def __init__(self):
#         self.data = [10,20,30]
    
#     def __iter__(self):
#         return iter(self.data)
# obj = Myclass()
# for item in obj:
#     print(item)
# # Output: 10 20 30

# #next(self):returns the next item from the iterator
# class Myclass:
#     def __init__(self):
#         self.data = [10, 20, 30]
#         self.index = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.index < len(self.data):
#             result = self.data[self.index]
#             self.index += 1
#             return result
#         else:
#             raise StopIteration 
# obj = Myclass()
# for item in obj:
#     print(item)
# # Output: 10 20 30

# #static method: use the def keyword, but you mark it with the @staticmethod decorator so that it doesn't receive the implicit first argument (self or cls).
# class Myclass:
#     @staticmethod
#     def greet(name):
#         return f"Hello, {name}!"
# print(Myclass.greet("Alice"))  # Output: Hello, Alice!
# #static method can be called using class name without creating object
# #static method cannot access instance variables or class variables directly

# #another example
# class MathOperations:
#     @staticmethod
#     def add(a, b):
#         return a + b

#     @staticmethod
#     def multiply(a, b):
#         return a * b
# print(MathOperations.add(5, 3))        # Output: 8
# print(MathOperations.multiply(5, 3))   # Output: 15



#to write employ info ,emp id, emp name, emp designation

class Employee:
    def __init__(self,name,id,designation):
        self.name = name
        self.id = id
        self.designation = designation
    def display_info(self):
        print(f"emp name: {self.name} emp id: {self.id} emp designation: {self.designation}")
obj1 = Employee("kavya","406","software")
obj1.designation = "Hr"
obj1.display_info()



# Employee class print only single data member(emp id)
class Employee:
    def __init__(self, emp_id, name, designation):  # Constructor with id, name, designation
        self.emp_id = emp_id                        # Assign employee ID
        self.name = name                            # Assign name
        self.designation = designation              # Assign designation

    def display_id(self):                            # Method to display only ID
        print(f"Employee ID: {self.emp_id}")       # Print ID only

# Create employee objects
e1 = Employee(101, "Kavya", "Software Engineer")  
e2 = Employee(102, "chintu", "Project Manager")     

# Display only employee IDs
e1.display_id()  
e2.display_id()   




# 1) What is the use of the __init__ method in a class?

# __init__ is the constructor in Python classes.

# It automatically gets called when an object is created.

# It initializes (assigns) values to the data members of a class.



class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        
obj1 = Student("Kavya", 101)
print(obj1.name, obj1.roll_no)



# 2) How do __str__ and __repr__ differ in object representation?

# __str__ → Returns a user-friendly string representation of the object (used with print()).

# __repr__ → Returns an official string representation (mainly for debugging).



class Student:
    def __repr__(self):
        return "Student(repr)"
    def __str__(self):
        return "Student(str)"

s = Student()
print(s)          # Calls __str__
print(repr(s))    # Calls __repr__

#-----------------------------------------
class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Marks: {self.marks}"
s1 = Student("John", 15, 90)
print(s1) 

# #repr(self): official string representation of the object
# #should return a string that will evalu() to recreate the object ,its used by repr()

class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def __repr__(self):
        return f"Student('{self.name}', {self.age}, {self.marks})"
s1 = Student("John", 15, 90)
print(repr(s1))

#----------------------------------------  

# 3) How can you overload operators using special methods like __add__, __mul__, etc.?

# Operator overloading lets you redefine how operators work for your objects.

# Example: + can be redefined with __add__.



class Number:
    def __init__(self, value):
        self.value = value
    def __add__(self, other):
        return self.value + other.value

a = Number(10)
b = Number(20)
print(a + b) 


#sub(self,other)
class Myclass:
    def __init__(self, value):  
        self.value = value

    def __sub__(self, other): 
        return Myclass(self.value - other.value)
obj1 = Myclass(10)
obj2 = Myclass(5)
obj3 = obj1 - obj2
print(obj3.value) 

#mul(self,other)
class Myclass:
    def __init__(self, value): 
        self.value = value

    def __mul__(self, other):  
        return Myclass(self.value * other.value)
obj1 = Myclass(5)
obj2 = Myclass(10)
obj3 = obj1 * obj2
print(obj3.value)

#------------------------------------
class MyNumber:
    def __init__(self, value):
        self.value = value

    # String representation for easy printing
    def __str__(self):
        return str(self.value)

    # Addition (+)
    def __add__(self, other):
        return MyNumber(self.value + other.value)

    # Subtraction (-)
    def __sub__(self, other):
        return MyNumber(self.value - other.value)

    # Multiplication (*)
    def __mul__(self, other):
        return MyNumber(self.value * other.value)
a = MyNumber(10)
b = MyNumber(3)

print("a + b =", a + b)      # 13
print("a - b =", a - b)      # 7
print("a * b =", a * b)      # 30
     

# 4) What is the role of __eq__, __lt__, __gt__, etc., in comparisons?


# These are comparison operator overloading methods.

# They define how objects are compared.

# Method	Operator
# __eq__	==
# __lt__	<
# __gt__	>
# __le__	<=
# __ge__	>=



class Student:
    def __init__(self, marks):
        self.marks = marks
    def __gt__(self, other):
        return self.marks > other.marks

s1 = Student(80)
s2 = Student(70)
print(s1 > s2)  

# 5) What does the __len__ method do in a custom class?

# It defines the behavior of the built-in len() function for objects.



class MyList:
    def __init__(self, items):
        self.items = items
    def __len__(self):
        return len(self.items)

ml = MyList([1,2,3,4])
print(len(ml)) 

# 6) How do __getitem__, __setitem__, and __delitem__ enable index access?



# __getitem__ → Access item by index

# __setitem__ → Modify item at index

# __delitem__ → Delete item at index



class MyList:
    def __init__(self):
        self.data = [10, 20, 30]
    def __getitem__(self, index):
        return self.data[index]
    def __setitem__(self, index, value):
        self.data[index] = value
    def __delitem__(self, index):
        del self.data[index]

ml = MyList()
print(ml[1])   # __getitem__ → 20
ml[1] = 200    # __setitem__
print(ml[1])   # 200
del ml[1]      # __delitem__
print(ml.data) # [10, 30]

# 7) What is the purpose of the __call__ method in a class?

# __call__ allows objects to be called like functions.



class Greet:
    def __call__(self, name):
        return f"Hello {name}"

g = Greet()
print(g("Kavya"))  # Object works like a function

# 8) How do __iter__ and __next__ enable iteration over objects?

# __iter__ → Returns the iterator object itself.

# __next__ → Returns the next value on each iteration.



class Count:
    def __init__(self, n):
        self.n = n
        self.i = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.i < self.n:
            self.i += 1
            return self.i
        else:
            raise StopIteration

c = Count(3)
for num in c:
    print(num)
    


#9. Claculator with static methods
# A @staticmethod belongs to the class, not the object.

# It does not take self or cls as its first argument.

# It is used when a method does not depend on class variables or instance variables.

# It behaves like a normal function but is inside a class for better organization.

# Can be called using class name or object name.    

class Calculator:
    # Static method to add two numbers
    @staticmethod
    def add(a, b):
        return a + b  

    # Static method to subtract two numbers
    @staticmethod
    def sub(a, b):
        return a - b  

    # Static method to multiply two numbers
    @staticmethod
    def mul(a, b):
        return a * b  

    # Static method to divide two numbers
    @staticmethod
    def div(a, b):
        return a / b if b != 0 else "Division by zero!"  

    # Static method to calculate power
    @staticmethod
    def power(a, b):
        return a ** b  

    # Static method to calculate square
    @staticmethod
    def square(a):
        return a * a  

    # Static method to calculate cube
    @staticmethod
    def cube(a):
        return a * a * a 



print(Calculator.add(10, 5))     
print(Calculator.sub(10, 5))     
print(Calculator.mul(10, 5))     
print(Calculator.div(10, 2))    
print(Calculator.power(2, 3))    
print(Calculator.square(4))     
print(Calculator.cube(3))




#Encapsulation:


# What is Encapsulation?

# Encapsulation is one of the main principles of Object-Oriented Programming (OOP).
# It means binding data (variables) and methods (functions) that work on that data into a single unit (class) and restricting direct access to some parts of it.

# In simple terms:

# You hide the internal details of a class.

# You control how data is accessed and modified (through methods, not directly).

# Example: Think of a capsule (medicine) — it hides the internal ingredients, only exposing what’s needed for use.

# Benefits of Encapsulation:
# 1. Data Hiding: Prevents external code from directly accessing and modifying internal data, reducing the risk of unintended interference.
# 2. Controlled Access: You can define methods to get or set data, allowing validation or transformation before any changes.
# 3. Improved Maintainability: Changes to internal implementation don’t affect external code as long


#private :
# Indicated with double underscore (__variable).
# Cannot be accessed directly outside the class.
# Helps enforce data hiding.



#public members are accessed directly.
# Accessible from anywhere (inside or outside the class).
# No restriction.



#protected :
# Indicated with a single underscore (_variable).
# Conventionally means: "Don’t access me directly outside the class."
# Still accessible, but it’s a warning to developers.



class Bank:
    def __init__(self, account_number, name, ifsc_code, balance, pin):
        self.account_number = account_number   # public
        self.name = name                       # public
        self._ifsc_code = ifsc_code            # protected
        self.__balance = balance               # private
        self.__pin = pin                       # private
    
    # Display account details (not showing pin for security)
    def disp(self):
        print("Account Number:", self.account_number)
        print("Account Holder:", self.name)
        print("IFSC Code:", self._ifsc_code)  # protected but accessible
        print("Balance:", self.__balance)


#  Create object
account1 = Bank("1234567890", "Kavya", "IFSC00123", 10000,1234)

# Call display method
account1.disp()

# Accessing protected attribute directly (not recommended, but possible)
print("\nDirect Access to Protected IFSC:", account1._ifsc_code)




# 1. Public Example

# Accessible from anywhere (inside and outside the class).

class Student:
    def __init__(self, name):
        self.name = name   # public variable
    
    def disp(self):
        print("Name:", self.name)


# Object
s1 = Student("Kavya")
s1.disp()

# Direct access (allowed)
print("Accessing public variable directly:", s1.name)      
  


# 2. Protected Example

# Convention only → Accessible outside, but should be avoided.
# (Indicated by single underscore _)

class Student:
    def __init__(self, name, age):
        self.name = name
        self._age = age   # protected variable
    
    def disp(self):
        print("f Name:", {self.name})
        print("Age:", {self._age})


# Object
s1 = Student("Kavya", 21)
s1.disp()

# Technically accessible (not recommended)
print("Accessing protected variable:", s1._age)



# 3. Private Example

# Not directly accessible outside the class.
# (Indicated by double underscore __)

#with getter method(by using or creating getter method we can able to print the private attribute)
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks   # private variable
    
    def disp(self):
        print("Name:", self.name, "| Marks:", self.__marks)

    # Getter method (to access private variable)
    def get_marks(self):
        return self.__marks


# Object
s1 = Student("Kavya", 95)
s1.disp()

# Direct access → Error
#print(s1.__marks)

# Access via method
print("Accessing private variable using getter:", s1.get_marks())



#without getter method(not anle to print the private attribute)
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks   # private variable
    
    def disp(self):
        print("Name:", self.name, "| Marks:", self.__marks)


# Object
s1 = Student("Kavya", 95)
s1.disp()

# Direct access (will give error)
#print(s1.__marks)

#  Access using name mangling
print("Forcefully accessing private variable:", s1._Student__marks)

        
 
 
# Student class demonstrating encapsulation
class Student:
    # Constructor: __init__ initializes the object
    def __init__(self, name, marks):
        self.__name = name  # Private attribute (cannot be accessed directly from outside)
        self.__marks = marks  # Private attribute

    # Getter method for name
    def get_name(self):
        return self.__name  # Returns the value of private attribute __name

    # Setter method for name
    def set_name(self, name):
        self.__name = name  # Updates the value of private attribute __name

    # Getter method for marks
    def get_marks(self):
        return self.__marks  # Returns the value of private attribute __marks

    # Setter method for marks with validation
    def set_marks(self, marks):
        if marks >= 0:
            self.__marks = marks  # Updates marks if valid
        else:
            print("Invalid marks")  # Error message if marks are negative

# Example usage of Student class
s = Student("kavya", 85)
print(s.get_name())  # Accessing private variable via getter -> Abhi
print(s.get_marks()) # Accessing private variable via getter -> 85
s.set_marks(90)      # Updating private variable via setter
print(s.get_marks()) # New marks -> 90

# ------------------------------------------------------------------------------

# BankAccount class demonstrating encapsulation
class BankAccount:
    # Constructor: initializes the account with a private balance
    def __init__(self, balance):
        self.__balance = balance  # Private variable

    # Method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount  # Add amount to balance
        else:
            print("Deposit must be positive")  # Error for invalid deposit

    # Method to withdraw money
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount  # Subtract amount from balance
        else:
            print("Invalid withdrawal amount")  # Error for invalid withdrawal

    # Getter method to check balance
    def get_balance(self):
        return self.__balance  # Returns current balance

# Example usage of BankAccount class
account = BankAccount(5000)
print("Initial Balance:", account.get_balance())  # -> 5000
account.deposit(2000)                             # Add 2000
print("Balance after deposit:", account.get_balance())  # -> 7000
account.withdraw(3000)                            # Subtract 3000
print("Balance after withdrawal:", account.get_balance())  # -> 4000


## Example: Bank Account using encapsulation
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder   # public attribute
        self.__balance = balance               # private attribute

    # Getter method to check balance
    def get_balance(self):
        return self.__balance

    # Setter method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} deposited successfully.")
        else:
            print("Deposit must be positive!")

    # Setter method to withdraw money
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"{amount} withdrawn successfully.")
        else:
            print("Invalid withdrawal amount!")

# Create a bank account object
account = BankAccount("Kavya", 5000)

# Access balance using getter
print("Initial Balance:", account.get_balance())

# Deposit money
account.deposit(2000)
print("Balance after deposit:", account.get_balance())

# Withdraw money
account.withdraw(3000)
print("Balance after withdrawal:", account.get_balance())

# Trying to withdraw invalid amount
account.withdraw(5000)  # Prints error

# Trying to access private attribute directly (will raise error)
#print(account.__balance)  # Uncommenting this line will raise an AttributeError
# Accessing private attribute using name mangling (not recommended)
print("Accessing private balance using name mangling:", account._BankAccount__balance)

#Inheterence:
# Inheritance is a fundamental concept in Object-Oriented Programming (OOP) that allows a class (called the child or subclass) to inherit properties and behaviors (attributes and methods) from another class (called the parent or superclass).
# This promotes code reusability and establishes a hierarchical relationship between classes.
# Example: Think of a general class "Animal" and a specific class "Dog" that inherits from "Animal". The "Dog" class can use the attributes and methods defined in the "Animal" class, while also having its own specific features.
# Benefits of Inheritance:
# 1. Code Reusability: You can use existing code without rewriting it.
# 2. Hierarchical Structure: It helps in organizing classes in a parent-child relationship.
# 3. Extensibility: You can add new features to existing classes without modifying them
# 4. Polymorphism: Child classes can override methods of the parent class to provide specific implementations.
# Types of Inheritance:
# 1. Single Inheritance: A child class inherits from one parent class.
# 2. Multiple Inheritance: A child class inherits from multiple parent classes.
# 3. Multilevel Inheritance: A class inherits from a child class, forming a chain.
# 4. Hierarchical Inheritance: Multiple child classes inherit from a single parent class.

#code examples:
# 1. Single Inheritance: A child class inherits from one parent class.
class Animal:
    def speak(self):
        return "Animal speaks"
class Dog(Animal):
    def bark(self):
        return "Dog barks"
d = Dog()
print(d.speak())  # Inherited method
print(d.bark())   # Child class method

# 2. Multiple Inheritance: A child class inherits from multiple parent classes.
class Flyer:
    def fly(self):
        return "Flying"
class Swimmer:
    def swim(self):
        return "Swimming"
class Duck(Flyer, Swimmer):
    def quack(self):
        return "Quack"
duck = Duck()
print(duck.fly())   # From Flyer
print(duck.swim())  # From Swimmer
print(duck.quack()) # From Duck

#another example:
class Father:
    def skills(self):
        return "Teacher"
class Mother:
    def skills(self):
        return "IT Employee"
class Child(Father, Mother):
    def skills(self):
        return "Student"
c = Child()
print(c.skills())  # Calls Child's skills method

# Father class

# Defines skills() → returns "Teacher"

# Mother class

# Defines skills() → returns "IT Employee"

# Child class

# Inherits from Father and Mother (class Child(Father, Mother)).

# Defines its own skills() method → returns "Student".

# This overrides the skills() method from both parents.



#another example:
# Parent class 1
class Eat:
    def eat(self):
        return "Eating"

# Parent class 2
class Drink:
    def drink(self):
        return "Drinking"

# Child class inheriting from both Eat and Drink
class Human(Eat, Drink):
    def speak(self):
        return "Speaking"

# Create object
h = Human()

# Calling methods
print(h.eat())    # From Eat
print(h.drink())  # From Drink
print(h.speak())  # From Human


# 3. Multilevel Inheritance: A class inherits from a child class, forming a chain.
class Vehicle:
    def start(self):
        return "Vehicle started"
class Car(Vehicle):
    def drive(self):
        return "Car is driving"
class ElectricCar(Car):
    def charge(self):
        return "Electric car is charging"
ecar = ElectricCar()
print(ecar.start())  # From Vehicle
print(ecar.drive())  # From Car
print(ecar.charge()) # From ElectricCar

# 4. Hierarchical Inheritance:multiple child classes inherit from a single parent class.
class Shape:
    def area(self):
        return "Calculating area"
class Circle(Shape):
    def area(self):
        return "Area of Circle"
class Square(Shape):
    
    def area(self):
        return "Area of Square"
circle = Circle()
square = Square()
print(circle.area())  # Circle's area method
print(square.area())  # Square's area method



# Parent class
class Vehicle:
    def info(self):
        print("This is a vehicle")

# Child class Car inherits from Vehicle
class Car(Vehicle):
    def wheels1(self):
        print("Car has 4 wheels")

# Child class Bike inherits from Vehicle
class Bike(Vehicle):
    def wheels2(self):
        print("Bike has 2 wheels")

# Using the Bike class
b = Bike()
b.info()       # Calls parent class method
b.wheels2()    # Calls Bike's own method 

# Using the Car class
c = Car()
c.info()       # Calls parent class method 
c.wheels1()    # Calls Car's own method



# Concepts shown:

# Single inheritance: Both Car and Bike inherit from Vehicle.

# Child class methods: wheels1() and wheels2() are specific to Car and Bike.



# info() method seems to be defined in the parent Vehicle class.

# Car code is commented out here, so only Bike is executed.


class Father:
    def quality1(self):
        print("Father: Hardworking")

class Mother:
    def quality2(self):
        print("Mother: Caring")

class Child(Father, Mother):
    def own(self):
        print("Child: Creative")

c = Child()
c.quality1()
c.quality2()
c.own()


# Concepts shown:

# Multiple inheritance: Child inherits from both Father and Mother.

# Method calling: Child can access methods from both parents.



class Vehicle:  # Parent class
    def fuel_type(self):
        print("Different vehicles use different fuels")

class Car(Vehicle):  # Child class
    def fuel_type1(self):  # Overriding parent method
        print("Car runs on Petrol or Diesel")
        super().fuel_type()  # Call parent method

class Bike(Vehicle):  # Child class
    def fuel_type2(self):
        print("Bike runs on Petrol")
        super().fuel_type()  # Call parent method

b = Bike()
b.fuel_type2()


# Concepts shown:

# Method overriding: Child classes Car and Bike define their own fuel_type method.

# super() function: Calls the parent class method from the child class.

# Polymorphism example: The same fuel_type() concept behaves differently in Car and Bike.




# 5. Example with method overriding
class Parent:
    def greet(self):
        return "Hello from Parent"
class Child(Parent):
    def greet(self):
        return "Hello from Child"
c = Child()
print(c.greet())  # Calls Child's greet method

#overriding for addition
class Parent:
    def add(self, a, b):
        return a + b
class Child(Parent):
    def add(self, a, b):
        return a + b + 10  # Adds extra 10
c = Child()
print(c.add(5, 3))  # Output: 18




#Single-Level Inheritance
# Parent class
class Animal:
    def sound(self):
        print("Animals make different sounds")  # General method for animals

# Child class inheriting from Animal
class Dog(Animal):
    def sound(self):
        super().sound()  # Call parent class method
        print("Dog barks")  # Additional behavior for Dog

# Example usage
d = Dog()
d.sound()

# Explanation:

# Dog inherits from Animal.

# super().sound() calls the parent method first.

# Child class adds its own behavior.

#Multi-Level Inheritance
# Grandparent class
class Grandparent:
    def property(self):
        print("Grandparent: Owns land")

# Parent class inherits from Grandparent
class Parent(Grandparent):
    def property(self):
        super().property()  # Call Grandparent method
        print("Parent: Owns a car")

# Child class inherits from Parent
class Child(Parent):
    def property(self):
        super().property()  # Call Parent method
        print("Child: Owns a bike")

# Example usage
c = Child()
c.property()


# Explanation:

# Child → Parent → Grandparent chain.

# super() calls the immediate parent method.

# Each class adds its own behavior.

#Multiple Inheritance
# Parent classes
class Father:
    def skills(self):
        print("Father: Knows driving")

class Mother:
    def skills(self):
        print("Mother: Knows cooking")

# Child class inherits from Father and Mother
class Child(Father, Mother):
    def skills(self):
        Father.skills(self)  # Call Father method
        Mother.skills(self)  # Call Mother method
        print("Child: Knows coding")  # Child-specific behavior

# Example usage
c = Child()
c.skills()


# Explanation:

# Child inherits from multiple parents.

# We explicitly call each parent’s method using ClassName.method(self).

#Hierarchical Inheritance
# Base class
class Vehicle:
    def fuel_type(self):
        print("Vehicle: Uses fuel")

# Derived classes inherit from Vehicle
class Car(Vehicle):
    def fuel_type(self):
        super().fuel_type()  # Call base class method
        print("Car: Runs on petrol or diesel")

class Bike(Vehicle):
    def fuel_type(self):
        super().fuel_type()  # Call base class method
        print("Bike: Runs on petrol")

# Example usage
c = Car()
b = Bike()
c.fuel_type()
b.fuel_type()

# Explanation:

# Multiple child classes inherit from a single parent class.

# Each child can override or extend the parent method.

#  Key Takeaways:

# Single-level → One parent → One child.

# Multi-level → Grandparent → Parent → Child.

# Multiple → One child → Multiple parents.

# Hierarchical → One parent → Multiple children.

# super() is used to call parent class methods.

# Child classes can override or extend parent behavior.


#polymorphism: It means "many forms". In programming, polymorphism allows methods to do different things based on the object it is acting upon, even if they share the same name.
# It allows the same method or operator to behave differently based on the context, such as the type of object or the number of arguments.
# Benefits of Polymorphism:
# 1. Code Reusability: Same method name can be used for different types.
# 2. Flexibility: Code can work with different data types or classes.
# 3. Simplified Code: Reduces complexity by using a common interface.


# Types of Polymorphism:
# 1. Compile-Time Polymorphism (Static Polymorphism): Achieved through method overloading or operator overloading.
# 2. Run-Time Polymorphism (Dynamic Polymorphism): Achieved through method overriding in inheritance.


# Examples:
# 1. Method Overloading (Compile-Time Polymorphism): Same method name with different parameters.
class Math:
    def add(self, a, b):
        return a + b
    def add(self, a, b, c):
        return a + b + c
m = Math()
print(m.add(2, 3, 4))  # Calls the second add method
#print(m.add(2, 3))  # This will raise an error because the first add method is overridden by the second one.

#another example for method overloading:
class Display:
    def show(self, a):
        return f"Single argument: {a}"
    def show(self, a, b):
        return f"Two arguments: {a}, {b}"
d = Display()
print(d.show(5, 10))  # Calls the second show method
#print(d.show(5))      # This will raise an error because the first show method is overridden by the second one.

#another example for method overloading:
class Calculator:
    def multiply(self, a, b):
        return a * b
    def multiply(self, a, b, c):
        return a * b * c
calc = Calculator()
print(calc.multiply(2, 3, 4))  # Calls the second multiply method.
#print(calc.multiply(2, 3))      # This will raise an error because the first multiply method is overridden by the second one.

#another example for method overloading:
class Greet:
    def greet(self, name):
        return f"Hello, {name}!"
    def greet(self, name, time_of_day):
        return f"Good {time_of_day}, {name}!"
g = Greet()
print(g.greet("Kavya", "morning"))  # Calls the second greet method
#print(g.greet("Kavya"))  # This will raise an error because the first greet method is overridden by the second one.

#another example for method overloading:
class Calculator:
    def multiply(self, a, b):
        return a * b
    def multiply(self, a, b, c):
        return a * b * c
calc = Calculator()
print(calc.multiply(2, 3, 4))  # Calls the second multiply method.
#print(calc.multiply(2, 3))      # This will raise an error because the first multiply method is overridden by the second one.


# 2. Operator Overloading (Compile-Time Polymorphism): Redefining operators for custom behavior.
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)
p1 = Point(2, 3)
p2 = Point(4, 5)
p3 = p1 + p2  # Calls __add__
print(f"Point after addition: ({p3.x}, {p3.y})")

# 3. Method Overriding (Run-Time Polymorphism): Child class provides specific implementation.(same method with different class)
class Animal:
    def sound(self):
        return "Animal makes a sound"
class Dog(Animal):
    def sound(self):
        return "Dog barks"
a = Animal()
d = Dog()
print(a.sound())  # Animal's sound
print(d.sound())  # Dog's sound


#add example for overriding:
class Parent:
    def add(self, a, b):
        return a + b
class Child(Parent):
    def add(self, a, b):
        return a + b + 10  # Adds extra 10
c = Child()
print(c.add(5, 3))  # Output: 18``

#another example for overriding:
class Vehicle:
    def move(self):
        return "Vehicle is moving"
class Car(Vehicle):
    def move(self):
        return "Car is driving"
v = Vehicle()
c = Car()
print(v.move())  # Vehicle's move
print(c.move())  # Car's move

#another example for overriding:
class Employee:
    def role(self):
        return "Employee role: General Worker"

class Manager(Employee):   # Child class
    def role(self):        # Overriding parent method
        return "Employee role: Manager"

class Developer(Employee): # Another Child class
    def role(self):
        return "Employee role: Software Developer"

# Objects
e = Employee()
m = Manager()
d = Developer()

print(e.role())  # Employee role: General Worker
print(m.role())  # Employee role: Manager
print(d.role())  # Employee role: Software Developer



#another example for overriding:
# Parent class
class Shape:
    def area(self):
        return "Calculating area"

# Child class 1 overrides area()
class Circle(Shape):
    def area(self):
        return "Area of Circle"

# Child class 2 overrides area()
class Square(Shape):
    def area(self):
        return "Area of Square"

# Create objects
circle = Circle()
square = Square()

# Calls overridden methods
print(circle.area())  
print(square.area()) 



#Abstraction: 
# Abstraction is one of the core principles of Object-Oriented Programming (OOP) that focuses on simplifying complex systems by hiding unnecessary details and exposing only the essential features.
# It allows programmers to work at a higher level of understanding, making it easier to manage complexity and improve code maintainability.
# Example: Think of a car. When you drive, you don’t need to understand how the engine works; you just need to know how to operate the steering wheel, pedals, and gear shift. The complex details of the engine are abstracted away.

# Benefits of Abstraction:
# 1. Simplification: Reduces complexity by hiding unnecessary details.
# 2. Improved Maintainability: Changes to the internal implementation do not affect external code.
# 3. Enhanced Focus: Allows developers to focus on high-level operations without getting bogged down by low-level details.
# 4. Reusability: Abstracted components can be reused in different contexts.
# 5.security: Sensitive data and implementation details can be hidden from unauthorized access.

# Types of Abstraction:
# 1. Data Abstraction: Hiding the internal data representation and exposing only necessary parts.
# 2. Control Abstraction: Hiding the control flow and exposing only high-level operations
# 3. Procedural Abstraction: Hiding the details of procedures and exposing only the interface.

# Examples:
# 1. Data Abstraction: Using classes to hide internal data representation.
class BankAccount:
    def __init__(self, account_number, balance):
        # __account_number and __balance are private attributes
        # (cannot be accessed directly outside the class)
        self.__account_number = account_number  
        self.__balance = balance                  

    def deposit(self, amount):
        # Deposit money only if amount is positive
        if amount > 0:
            self.__balance += amount   # update balance
            print(f"Deposited: {amount}")
        else:
            print("Deposit must be positive!")  # invalid input

    def withdraw(self, amount):
        # Allow withdrawal only if:
        # 1. amount is greater than 0
        # 2. amount is less than or equal to current balance
        if 0 < amount <= self.__balance:
            self.__balance -= amount   # reduce balance
            print(f"Withdrew: {amount}")
        else:
            print("Invalid withdrawal amount!")  # insufficient balance or wrong amount

    def get_balance(self):
        # Getter method → provides controlled access
        # to private variable __balance
        return self.__balance  
    
#  Example Usage 

# Create an object with account number and initial balance
account = BankAccount("1234567890", 1000)

# Deposit 500 → increases balance to 1500
account.deposit(500)

# Withdraw 200 → reduces balance to 1300
account.withdraw(200)

# Access balance only via method (not directly)
print("Current Balance:", account.get_balance())


# Explanation:
# The internal details of account number and balance are hidden (private).
# Users interact with the account through public methods (deposit, withdraw, get_balance).


# Abstraction in OOPs

# Definition:
# Abstraction is the concept of hiding the internal implementation details of a class and showing only the essential features to the user. It allows you to focus on what an object does rather than how it does it.

# In Python, abstraction can be achieved using abstract classes and abstract methods with the help of the abc module.

# Key Points

# Abstraction hides unnecessary details from the user.

# Provides a simple interface to interact with complex systems.

# Implemented using abstract classes and abstract methods in Python.


#  Abstract Class

# An abstract class is a class that cannot be instantiated on its own. It is meant to be a blueprint for other classes.

# It may contain abstract methods (without implementation) and/or regular methods (with implementation).

# You cannot create an object of an abstract class directly.

# Abstract Method

# An abstract method is a method that declares the signature but does not provide implementation.

# It’s meant to force subclasses to provide their own implementation.

# Declared using the @abstractmethod decorator in Python.

#examples:
from abc import ABC, abstractmethod
# Abstract class
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass  # Abstract
# method (no implementation)
# Child class implementing the abstract method
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius  # Circle area formula
# Child class implementing the abstract method
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height  # Rectangle area formula
# Create objects of child classes
circle = Circle(5)
rectangle = Rectangle(4, 6)
# Call the area method
print("Circle Area:", circle.area())  
print("Rectangle Area:", rectangle.area())   



#example:2
from abc import ABC, abstractmethod
import math

# Abstract class
class Shape(ABC):
    
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass

# Concrete class for Circle
class Circle(Shape):
    
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        return 2 * math.pi * self.radius

# Concrete class for Rectangle
class Rectangle(Shape):
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

# Using the classes
circle = Circle(5)
print("Circle Area:", circle.area())         
print("Circle Perimeter:", circle.perimeter())

rect = Rectangle(4, 6)
print("Rectangle Area:", rect.area())         
print("Rectangle Perimeter:", rect.perimeter()) 




#example code for abstraction:
# Import abstract base class module
from abc import ABC, abstractmethod

# Abstract class
class Vehicle(ABC):
    
    # Abstract method (no implementation)
    @abstractmethod
    def start(self):
        pass
    
    @abstractmethod
    def stop(self):
        pass

# Derived class (child class)
class Car(Vehicle):
    
    # Implementing abstract methods
    def start(self):
        print("Car is starting with a key.")
    
    def stop(self):
        print("Car is stopping with brakes.")

# Using the class
my_car = Car()
my_car.start()  
my_car.stop() 




#Abstraction in notification system:
# Import abstract base class module
from abc import ABC, abstractmethod

# Abstract class
class Notification(ABC):
    
    @abstractmethod
    def send(self, message):
        pass

# Concrete class for Email Notification
class EmailNotification(Notification):
    
    def send(self, message):
        print(f"Sending Email: {message}")

# Concrete class for SMS Notification
class SMSNotification(Notification):
    
    def send(self, message):
        print(f"Sending SMS: {message}")

# Using the classes
email = EmailNotification()
email.send("Hello via Email!") 

sms = SMSNotification()
sms.send("Hello via SMS!")     
  











           








    






