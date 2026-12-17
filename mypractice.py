#class practice 
# class Firstclass:
#     print("Hello, welcome you!")

# my_first_object = Firstclass()

# print(my_first_object)

# class Student:
#     name = "Abhishek"
#     age = 23

#     def study(self):
#         print("Student is studing")

# student1 = Student()

# print(student1.name)
# student1.study()

# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def display(self):
#         print("Student Name : ", self.name)
#         print("Student Age : ", self.age)


# student1 = Student("Abhishek", 23)

# student1.display()

# class BankAccount:
#     def __init__(self,name,balance):
#         self.name = name
#         self.balance = balance

#     def check_balance(self):
#         print("Account Holder :", self.name)
#         print("Available balance :",self.balance)

#     def deposit(self,amount):
#         self.balance += amount
#         print("Deposit amount : ", amount)
#         print("New Balance :",self.balance)


# account1 = BankAccount("Abhishek",10000)
# account1.check_balance()

# account1.deposit(2000)
# account1.check_balance()
    
# products = {

#             "Apple" : 30,
#             "Banana" : 10,
#             "Mango" : 50
# }

# cart = {
#     "Apple" : 2,
#     "Banana" : 6,
#     "Mango" : 3
# }
#Class practice 
# class Student:
#     name = "Abhishek"
#     age = 25 

#     def display(self):
#         print("Name :",self.name)
#         print("Age :", self.age)

# obj = Student()

# obj.display()


# class Student:

#     def display(self):
#         print("Student details!")

# student1 = Student()
# student2 = Student()
# student3 = Student()
# student4 = Student()

# student4.display()
# student1.display()

# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age 

#     def display(self):
#         print("Name :", self.name)
#         print("Age :",self.age)

# student1 = Student("Abhishek",30)
# student2 = Student("Ankit",28)
# student3 = Student("Atul",26)

# student1.display()
# student3.display()
        

# class Employee:
#     def __init__(self,name,salary,code,profile):
#         self.name = name
#         self.salary = salary
#         self.code = code
#         self.profile = profile

# employee1 = Employee("Abhishek",50000,"em210","python dev")

# # print(employee1.salary)
        
# class Bank:
#     def __init__(self,name,amount):
#         self.name = name
#         self.amount = amount

#     def deposit(self,deposit_amount):
#         self.amount += deposit_amount

#     def withdraw(self,withdraw_amount):
#         self.amount -= withdraw_amount

#     def display(self):
#         print("Name :", self.name)
#         print("Balance :",self.amount)

# account1 = Bank("Abhishek",5000)

# account1.deposit(2000)
# account1.display()

# account1.withdraw(500)
# account1.display()

# class Employee:
#     company = "Microtech"

#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

#     def display(self,name,salary):
#         print("Name :",self.name)
#         print("Salary :", self.salary)


# emp1 = Employee("Abhishek",30000)
# emp1.display("Abhishek",30000)
# print(emp1.company)

# class Student:
#     name = "Abhsihek"
#     age = 25

# student1 = Student()
# print(student1.name)

# class Student():
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age



# student1 = Student("Abhishek", 25)
# student2 = Student("Atul",27)

# print(student1.name,student1.age)
# print(student2.age)
        
# class Employee():
#     def __init__(self,name):
#         self.name = name

#     def display(self,name):
#         print(self.name)


# em1 = Employee("Abhishek")

# em1.display()


# class Calculator:

#     def add(self,a,b):
#         return a + b

#     def subtract(self,a,b):
#         return a - b



# cal =  Calculator()

# print(cal.add(10,20))
# print(cal.subtract(50,30))

# class Bankaccount:
#     def __init__(self,balance):
#         self.balance = balance

#     def deposit(self,amount):
#         self.balance += amount


# account = Bankaccount(50000)

# account.deposit(1000)
# print(account.balance)

# class Bankaccount:

#     def __init__(self,balance):
#         self.balance = balance

#     def deposit(self,amount):
#         self.balance += amount

#     def withdraw(self,amount):
#         self.balance -= amount


# ah = Bankaccount(10000)

# ah.deposit(2000)

# ah.withdraw(4000)

# print(ah.balance)
#===============================================================================