# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def set_details(self):
#         print(f"student name: {self.name}, student age: {self.age}")
# s1 = Student("kavya","25")
# s2 = Student("chintu","30")
# s1.set_details()


# #method:2
# class Student:
#     def set_details(self,name):
#         self.name = name
# s1 = Student()
# s1.set_details("kavya")
# print(s1.name)



# #to write employ info ,emp id, emp name, emp designation

# class Employee:
#     def __init__(self,name,id,designation):
#         self.name = name
#         self.id = id
#         self.designation = designation
#     def display_info(self):
#         print(f"emp name: {self.name} emp id: {self.id} emp designation: {self.designation}")
# obj1 = Employee("kavya","406","software")
# # obj1.display_info()
# obj1.designation = "Hr"
# obj1.display_info()


# #to write employ info ,emp id, emp name, emp designation

# class Employee:
#     def __init__(self,name,id,designation):
#         self.name = name
#         self.id = id
#         self.designation = designation
#     def update_designation(self,new_designation):
#         self.designation = new_designation
# obj1 = Employee("kavya","406","software")
# print("old designation: ",obj1.designation)
# obj1.update_designation("Hr")
# print("new designation: ",obj1.designation)



# class Employee:
#     def __init__(self, name, id, designation):   # Constructor
#         self.name = name
#         self.id = id
#         self.designation = designation

#     def update_designation(self, new_designation):  # Method to update designation
#         self.designation = new_designation

#     def display_info(self):   # Method to print all employee details
#         print(f"Employee Name: {self.name}, ID: {self.id}, Designation: {self.designation}")


# # Create object
# obj1 = Employee("Kavya", "406", "Software")

# # Print old details
# print("Before Update:")
# obj1.display_info()

# # Update designation
# obj1.update_designation("HR")

# # Print new details
# print("\nAfter Update:")
# obj1.display_info()


# class Employee:
#     def __init__(self,name,id,designation):
#         self.name = name
#         self.id = id
#         self.designation = designation
# #creating object
# obj1 = Employee("chintu","407","software")
# print(obj1.name)
# print(obj1.id)
# print(obj1.designation)
# print(id(obj1))  #prints the address of the object


# #adding new name
# obj1.name = "kavya"
# print(obj1.name)

# #updating id
# obj1.id = 250
# print(obj1.id)

# #modifying designation
# obj1.designation = "Hr"
# print(obj1.designation)

# #if u want to display all at once need to creat one more method
# class Employee:
#     def __init__(self,name,id,designation):
#         self.name = name
#         self.id = id
#         self.designation = designation
#     def display_info(self):
#         print(f"emp name: {self.name} emp id: {self.id} emp designation: {self.designation}")
# obj1 = Employee("kavya","406","software")
# obj1.display_info()


# #adding new name
# obj1.name = "kavya"
# print(obj1.name)

# #updating id
# obj1.id = 250
# print(obj1.id)

# #modifying designation
# obj1.designation = "Hr"
# print(obj1.designation)
# obj1.display_info()


# class Marks:
#     def __init__(self, sub1, sub2, sub3):  
#         self.sub1 = sub1
#         self.sub2 = sub2
#         self.sub3 = sub3

#     def total(self):                       
#         return self.sub1 + self.sub2 + self.sub3

#     def average(self):                    
#         return self.total() / 3


# m = Marks(80, 75, 90)                     
# print("Total:", m.total())                
# print("Average:", m.average()) 


















# # # ---------------- BANK ACCOUNT CLASS ----------------
# # class BankAccount:
# #     def __init__(self, owner, balance=0):   # Constructor initializes owner and balance
# #         self.owner = owner                  # Assign owner name
# #         self.balance = balance              # Default balance = 0 (if not given)

# #     def deposit(self, amount):              # Method to deposit money
# #         self.balance += amount              # Increase balance by given amount

# #     def withdraw(self, amount):             # Method to withdraw money
# #         self.balance -= amount              # Decrease balance by given amount

# #     def show(self):                         # Method to display account details
# #         print(f"Owner: {self.owner}, Balance: {self.balance}")


# # # Create object and test methods
# # acc = BankAccount("Abhi", 1000)  # Account with owner Abhi and initial balance 1000
# # acc.deposit(500)                 # Deposit 500 → balance = 1500
# # acc.withdraw(200)                # Withdraw 200 → balance = 1300
# # acc.show()                       # Print details


# # # ---------------- MARKS CLASS ----------------
# # class Marks:
# #     def __init__(self, sub1, sub2, sub3):  # Constructor with 3 subjects
# #         self.sub1 = sub1
# #         self.sub2 = sub2
# #         self.sub3 = sub3

# #     def total(self):                       # Method to calculate total marks
# #         return self.sub1 + self.sub2 + self.sub3

# #     def average(self):                     # Method to calculate average marks
# #         return self.total() / 3


# # m = Marks(80, 75, 90)                      # Create object with marks
# # print("Total:", m.total())                 # Prints 245
# # print("Average:", m.average())             # Prints 81.66


# # # ---------------- SHOPPING CART ----------------
# # class ShoppingCart:
# #     def __init__(self):                    # Constructor initializes empty list
# #         self.items = []

# #     def add_item(self, item):               # Method to add items to cart
# #         self.items.append(item)

# #     def show_cart(self):                    # Method to show cart items
# #         print("Cart Items:", self.items)


# # cart = ShoppingCart()                      # Create shopping cart object
# # cart.add_item("Milk")                      # Add milk
# # cart.add_item("Bread")                     # Add bread
# # cart.show_cart()                           # Show cart items


# # # ---------------- STUDENT CLASS ----------------
# # class Student:
# #     def __init__(self, name, grade):        # Constructor with name and grade
# #         self.name = name
# #         self.grade = grade

# #     def result(self):                       # Method to check pass/fail
# #         if self.grade >= 50:
# #             return "Pass"
# #         else:
# #             return "Fail"


# # s1 = Student("Ravi", 75)                   # Ravi has 75 (Pass)
# # s2 = Student("Anil", 45)                   # Anil has 45 (Fail)
# # print(s1.name, s1.result())                # Ravi Pass
# # print(s2.name, s2.result())                # Anil Fail


# # # ---------------- ATTENDANCE ----------------
# # class Attendance:
# #     def __init__(self, student, days_present, total_days):  # Constructor
# #         self.student = student
# #         self.days_present = days_present
# #         self.total_days = total_days

# #     def percentage(self):                   # Attendance percentage
# #         return (self.days_present / self.total_days) * 100


# # a1 = Attendance("Abhi", 80, 100)           # Abhi present 80 out of 100 days
# # print(f"Attendance %: {a1.percentage()}")  # Prints 80.0


# # # ---------------- ATM CLASS ----------------
# # class ATM:
# #     def __init__(self, balance=0):          # Constructor initializes balance
# #         self.balance = balance

# #     def withdraw(self, amount):             # Withdraw money
# #         if amount <= self.balance:
# #             self.balance -= amount
# #             print("Withdrawal Successful! Balance:", self.balance)
# #         else:
# #             print("Insufficient Balance!")

# #     def deposit(self, amount):              # Deposit money
# #         self.balance += amount
# #         print("Deposit Successful! Balance:", self.balance)


# # atm = ATM(1000)                             # ATM object with balance 1000
# # atm.deposit(500)                            # Deposit → 1500
# # atm.withdraw(300)                           # Withdraw → 1200


# # # ---------------- REPORT CARD ----------------
# # class ReportCard:
# #     def __init__(self, name, marks):        # Constructor with student name & marks list
# # #         self.name = name
# # #         self.marks = marks

# # #     def total(self):                        # Calculate total marks
# # #         return sum(self.marks)

# # #     def percentage(self):                   # Calculate percentage
# # #         return self.total() / len(self.marks)


# # # r1 = ReportCard("Anil", [78, 85, 92, 67, 80])
# # # print("Total:", r1.total())                # Total = 402
# # # print("Percentage:", r1.percentage())      # Avg = 80.4


# # # # ---------------- RESTAURANT BILL ----------------
# # # class RestaurantBill:
# # #     def __init__(self):                     # Constructor initializes empty list and total
# # #         self.items = []
# # #         self.total = 0

# # #     def add_item(self, item, price):        # Add item with price
# # #         self.items.append(item)
# # #         self.total += price

# # #     def show_bill(self):                    # Show bill details
# # #         print("Items:", self.items)
# # #         print("Total Bill:", self.total)


# # # bill = RestaurantBill()                     # Create object
# # # bill.add_item("Pizza", 300)                 # Add pizza
# # # bill.add_item("Burger", 150)                # Add burger
# # # bill.show_bill()                            # Show bill


# # # # ---------------- CINEMA HALL ----------------
# # # class CinemaHall:
# # #     def __init__(self, name, seats):        # Constructor with hall name and seats
# # #         self.name = name
# # #         self.seats = seats

# # #     def book_seat(self):                    # Book seat if available
# # #         if self.seats > 0:
# # #             self.seats -= 1
# # #             print("Seat booked! Remaining:", self.seats)
# # #         else:
# # #             print("No seats available!")


# # # hall = CinemaHall("PVR", 3)                 # Hall with 3 seats
# # # hall.book_seat()                            # Seat booked → 2 left
# # # hall.book_seat()                            # Seat booked → 1 left
# # # hall.book_seat()                            # Seat booked → 0 left
# # # hall.book_seat()                            # No seats available!



# class Bank:
#     def __init__(self, account_number, name, ifsc_code, balance, pin):
#         self.account_number = account_number   # public
#         self.name = name                       # public
#         self._ifsc_code = ifsc_code            # protected
#         self.__balance = balance               # private
#         self.__pin = pin                       # private
    
#     # Display account details (not showing pin for security)
#     def disp(self):
#         print("Account Number:", self.account_number)
#         print("Account Holder:", self.name)
#         print("IFSC Code:", self._ifsc_code)  # protected but accessible
#         print("Balance:", self.__balance)


# #  Create object
# account1 = Bank("1234567890", "Kavya", "IFSC00123", 10000, 1234)

# # Call display method
# account1.disp()

# # Accessing protected attribute directly (not recommended, but possible)
# print("\nDirect Access to Protected IFSC:", account1._ifsc_code)




# # Student class demonstrating encapsulation
# class Student:
#     # Constructor: __init__ initializes the object
#     def __init__(self, name, marks):
#         self.__name = name  # Private attribute (cannot be accessed directly from outside)
#         self.__marks = marks  # Private attribute

#     # Getter method for name
#     def get_name(self):
#         return self.__name  # Returns the value of private attribute __name

#     # Setter method for name
#     def set_name(self, name):
#         self.__name = name  # Updates the value of private attribute __name

#     # Getter method for marks
#     def get_marks(self):
#         return self.__marks  # Returns the value of private attribute __marks

#     # Setter method for marks with validation
#     def set_marks(self, marks):
#         if marks >= 0:
#             self.__marks = marks  # Updates marks if valid
#         else:
#             print("Invalid marks")  # Error message if marks are negative

# # Example usage of Student class
# s = Student("kavya", 85)
# print(s.get_name())  # Accessing private variable via getter -> Abhi
# print(s.get_marks()) # Accessing private variable via getter -> 85
# s.set_marks(90)      # Updating private variable via setter
# print(s.get_marks()) # New marks -> 90

# # ------------------------------------------------------------------------------

# # BankAccount class demonstrating encapsulation
# class BankAccount:
#     # Constructor: initializes the account with a private balance
#     def __init__(self, balance):
#         self.__balance = balance  # Private variable

#     # Method to deposit money
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount  # Add amount to balance
#         else:
#             print("Deposit must be positive")  # Error for invalid deposit

#     # Method to withdraw money
#     def withdraw(self, amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount  # Subtract amount from balance
#         else:
#             print("Invalid withdrawal amount")  # Error for invalid withdrawal

#     # Getter method to check balance
#     def get_balance(self):
#         return self.__balance  # Returns current balance

# # Example usage of BankAccount class
# account = BankAccount(5000)
# print("Initial Balance:", account.get_balance())  # -> 5000
# account.deposit(2000)                             # Add 2000
# print("Balance after deposit:", account.get_balance())  # -> 7000
# account.withdraw(3000)                            # Subtract 3000
# print("Balance after withdrawal:", account.get_balance())  # -> 4000

class Animal:
    def speak(self):
        return "Animal speaks"
class Dog(Animal):
    def bark(self):
        return "Dog barks"
d = Dog()
print(d.speak())  # Inherited method
print(d.bark())   # Child class method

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