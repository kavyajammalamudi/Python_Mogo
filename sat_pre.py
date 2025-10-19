class Car:
   
    brand = "Toyota"

# Creating objects (instances) of the class
car1 = Car()  
car2 = Car()   
print(car1.brand)   
print(car2.brand) 




#Instance variables:
class Student:
    def __init__(self, name, roll_no):
        self.name = name        
        self.roll_no = roll_no  
s1 = Student("siri", 101)
s2 = Student("alexa", 102)

print(s1.name)  
print(s2.name)


# #instance method:
# class Student:
#     def __init__(self, name, roll_no, marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.marks = marks

#     def display(self):
#         print(f"Name: {self.name}")
#         print(f"Roll No: {self.roll_no}")
#         print(f"Marks: {self.marks}")
        
# # Creating objects of the Student class
# s1 = Student("siri", 101, 95)
# s2 = Student("alexa", 102, 90)

# # Displaying details of both objects
# s1.display()
# print("-" * 30)
# s2.display()
# print("-" * 30)


#instance method:
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):  # Instance method
        print(f"Name: {self.name}, Marks: {self.marks}")

s1 = Student("Kavya", 90)
s1.display()  


#class variable:
class Student:
    school_name = "ABC School"   # Class variable (shared)

    def __init__(self, name):
        self.name = name         # Instance variable

s1 = Student("alexa")
s2 = Student("siri")

print(s1.school_name)   
print(s2.school_name)   

# Change class variable
Student.school_name = "XYZ School"
print(s1.school_name)   
print(s2.school_name)   

 