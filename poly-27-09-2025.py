# 1. Method Overloading (Compile-Time Polymorphism): Same method name with different parameters.
class Math:
    def add(self, a, b):
        return a + b
    def add(self, a, b, c):
        return a + b + c
m = Math()
print(m.add(2, 3, 4))  # Calls the second add method
#print(m.add(2, 3))  

# 2. Operator Overloading (Compile-Time Polymorphism): Redefining operators for custom behavior.
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
    def __add__(self, other):
        return Book(f"{self.title} & {other.title}", self.pages + other.pages)
b1 = Book("Book A", 100)
b2 = Book("Book B", 150)
b3 = b1 + b2  # Uses the overloaded + operator
print(f"Combined Book: {b3.title}, Total Pages: {b3.pages}")  

# 3. Method Overriding (Run-Time Polymorphism): Subclass provides specific implementation of a method defined in superclass.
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