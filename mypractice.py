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
#===========================================================================================
# class Bankaccount:
#     def __init__(self,balance):
#         self.__balance = self.balance

#     def deposit(self,amount):
#         if amount > 0 :
#             self.__balance += amount

#     def get_balance(self):
#         return self.__balance

# ah = Bankaccount(50000)

# ah.deposit(35000)

# print(ah.get_balance())
        
# class Employee:
#     def __init__(self,name):
#         self.name = name

#     def display(self):
#         print(self.name)


# class Tester(Employee):
#     def test(self):
#         print("Testing application")


# em = Tester("Rahul")

# em.display()

# em.test()
        
# class Bank:
#     def __init__(self,salary):
#          self.salary = salary
        
#     def display(self,name):
#         print(name)

# b = Bank(5000)
# print(b.salary)
# b.display("Rahul")

# class Student:
#     def __init__(self,name,rollnumber,marks):
#         self.name = name
#         self.rollnumber = rollnumber
#         self.marks = marks

#     def display(self):
#         print("Name : ",self.name)
#         print("Rollnumber :",self.rollnumber)
#         print("Marks : ",self.marks)

# st = Student("Abhishek",1234,90)

# st.display()
#================================================================================
# class Employee:
#     def __init__(self,name,monthly_salary):
#         self.name = name
#         self.monthly_salary = monthly_salary
#         self.annual_salary = monthly_salary * 12

#     def display(self):
#         print("Employee Name :",self.name)
#         print("Monthly Salary:", self.monthly_salary)
#         print("Annual Salary:", self.annual_salary)

# em = Employee("Abhishek",50000)
# em.display()
        
# class Rectangle:
#     def __init__(self,length,width):
#         self.length = length
#         self.width = width
#         self.area = length * width
#         self.perimeter = 2 * (length + width)
   
#     def display(self):
#         print("Length : ",self.length)
#         print("Width : ",self.width)
#         print("Area :",self.area)
#         print("Perimeter :",self.perimeter)

# cal = Rectangle(20,30)
# cal1 = Rectangle(40,30)
# cal.display()

# cal1.display()

# class Mobile:
#     def __init__(self,brand,model,price):
#         self.brand = brand
#         self.model = model
#         self.price = price

#     def display(self):
#         print("Brand :",self.brand)
#         print("Model :",self.model)
#         print("Price :",self.price)   

# mobile1 = Mobile("Samsumg","S2S",20000)   
# mobile2 = Mobile("iphone","iphone 16",80000)   

# mobile1.display()
# mobile2.display()
        
# class BankAccount:
#     def __init__(self,name,balance):
#         self.name = name 
#         self.balance = balance

#     def account_details(self):
#         print("Account Holder:",self.name)
#         print("Initial Balance:",self.balance)

#     def deposit(self,d_amount):
#         self.balance += d_amount
#         print("Deposited:",d_amount)
#         print("Current balance:",self.balance)

#     def withdraw(self,w_amount):
#         if w_amount < self.balance:
#             self.balance -= w_amount
#             print("Withdraw:",w_amount)
#             print("Current balance:",self.balance)
#         else :
#             print("Insufficient Balance!")

#     def check_balance(self):
#         print("Current Balance:",self.balance)
    

# ah = BankAccount("Abhishek",5000)
# ah.account_details()

# ah.deposit(3000)
# ah.withdraw(120000)
# ah.check_balance()

# class ShoppingCart:
#     def __init__(self):
#         self.products = {}

#     def add_product(self,product_name,price):
#         self.products[product_name] = price

#     def display_products(self):
#         for product,price in self.products.items():
#             print(self.products)

#     def calculate_bill(self):
#         total = 0
#         for price in self.products.values():
#             total += price
#         return total

#     def generate_bill(self):

# class Atm:
#     global pin 
#     pin = "1234"
#     global initial_balance
#     global check_balance
#     initial_balance = 5000
#     def __init__(self):
#         pass
        

#     def verify_pin(self):
#         print("Welcome to ATM")
#         enter_pin= input("Enter your pin : ")
#         if enter_pin == pin:
#             print("Login Successful!")
#             while True:
#                 print("1. Check Balance")
#                 print("2. Deposit")
#                 print("3. Withdraw")
#                 print("4. Exit")
#                 enter_choice = input("Enter your choice : ")
#                 if enter_choice == "1":
#                     check_balance = initial_balance
#                     print("Check Balance : ",check_balance)
                    
#                 elif enter_choice == "2":
#                     deposit_amount = float(input("Enter deposit amount : "))
#                     check_balance += deposit_amount
#                     print("Deposit Amount : ", deposit_amount)
#                     print("Current Balance :",check_balance)
#                 elif enter_choice == "3":
#                     withdraw_amount = float(input("Enter withdraw amount : "))
#                     check_balance -= withdraw_amount
#                     print("Withdraw Amount : ", withdraw_amount)
#                     print("Current Balance :",check_balance)
#                 else :
#                     enter_choice = "4"
#                     print("Thank you for choosing!")
#                     break

#         else : 
#             print("Wrong pin !")

# ac = Atm()
# ac.verify_pin()
                
#=====================================================================================
# Employee Salary Calculator
# Create an Employee class.
# Requirements:
# - Accept employee name, ID and basic salary.
# - Calculate HRA = 20% of basic salary.
# - Calculate DA = 10% of basic salary.
# - Calculate total salary.
# - Display employee details and salary.

# class Employee:
#     def __init__(self,name,id,basic_salary):
#         self.name = name
#         self.id = id
#         self.basic_salary = basic_salary

#     def calculate_hra(self):
#        self.hra = (self.basic_salary * 20 ) / 100
        

#     def calculate_da(self):
#         self.da = (self.basic_salary * 10 ) / 100
        

#     def total_salary(self):
#         print("Total Salary : ",self.basic_salary + self.hra + self.da)

# em = Employee("Abhishek",102,50000)

# em.calculate_hra()
# em.calculate_da()
# em.total_salary()
#=================================================================================
# Student Result Management
# Create a Student class.
#Requirements:
# - Accept student name and marks in 5 subjects.
# - Calculate total marks.
# - Calculate percentage.
# - Assign grades:
#   - 90% or above = A
#   - 75% or above = B
#   - 60% or above = C
#   - Below 60% = D

# class Student:
    
#     def __init__(self,name,maths,science,english,history,computer):
#         self.name = name
#         self.maths = maths
#         self.science = science
#         self.english = english
#         self.history = history
#         self.computer = computer
        

#     def calculate_marks(self):
#         self.total_marks = self.maths + self.science + self.english + self.history + self.computer

#     def calculate_percentage(self):
#         self.percentage = self.total_marks / 5

#     def assign_grade(self):
#         if self.percentage >= 90:
#             return "A"
#         elif self.percentage >= 75:
#             return "B"
#         elif self.percentage >= 60:
#             return "C"
#         else:
#             return "D"

#     def student_details(self):
#         print("Student : ",self.name)
#         print("Total Marks :", self.total_marks)
#         print("Percentage : ",self.percentage)
#         print("Grade : ", self.assign_grade())

# student1 = Student("Abhishek",45,76,88,92,53)

# student1.calculate_marks()
# student1.calculate_percentage()
# student1.assign_grade()
# student1.student_details()
#=========================================================================================
# ATM Simulator
# Requirements:
# - Create a PIN verification system.
# - Allow maximum 3 incorrect attempts.
# - Provide deposit, withdrawal and balance-check options.
# - Store transaction history in a list.
# - Display transaction history when requested.

# class AtmSimulator:
    
#     def __init__(self,pin,initial_balance):
#         self.pin = pin
#         self.initial_balance = initial_balance

        
#     def pin_verification(self):
#         self.transation_history = {}
#         self.deposit_amount = 0
#         self.withdraw_amount = 0
#         attempts  = 0
#         while attempts < 3:
#             print("Welcome to ATM")
#             enter_pin = input("Enter your pin : ")
#             if enter_pin == self.pin:
#                 print("1. Check Balance ")
#                 print("2. Deposit ")
#                 print("3. Withdraw ")
#                 print("4. Transaction History ")
#                 print("5. Exit ")
#                 choose = input("Enter your choice : ")
#                 if choose == "1":
#                     print("Current Balance : ",self.initial_balance)
#                 elif choose == "2":
#                     deposit_amount = float(input("Enter deposit amount : "))
#                     self.initial_balance += deposit_amount
#                     self.deposit_amount += deposit_amount
#                     print("Deposit amount : ",deposit_amount)
#                     print("Available balance :",self.initial_balance)
#                 elif choose == "3":
#                     withdraw_amount = float(input("Enter withdraw amount : "))
#                     self.initial_balance -= withdraw_amount
#                     self.withdraw_amount += withdraw_amount
#                     print("Deposit amount : ",withdraw_amount)
#                     print("Available balance :",self.initial_balance)
#                     pass
#                 elif choose == "4":
#                     self.transation_history["deposite amount"] = self.deposit_amount
#                     self.transation_history["withdraw amount"] = self.withdraw_amount
#                     self.transation_history["Availabel balance"] = self.initial_balance
#                     for key,value in self.transation_history.items():
#                         print(key,":",value)
#                 elif choose == "5 ":
#                     print("Thank you choosing this !")
#                     break
#             else :
#                 attempts += 1
#                 print("Invalid pin !")
#                 print("Remaning attempts : ", 3 - attempts)
#             ask = input("Do you want to continue (yes/no) : ")
#             if ask == "yes" :
#                 continue
#             elif ask == "no":
#                 break
#             else :
#                 print("Invalid input!")
                

# ac = AtmSimulator("1234",5000)
# ac.pin_verification()

# class Library:
#     books = {}
#     def __init__(self):
#         pass

#     def store_books(self):
#         add_books = input("Enter your book name to add : ")


#=================================================================================
# Student result calculator
# Concepts: Variables, input, if-else
# Requirements:
# - Accept student name.
# - Accept marks in 3 subjects.
# - Calculate total and percentage.
# - Display Pass if all subjects have at least 33 marks; otherwise Fail.
# def student():
#     student_name = input("Enter student name : ")
#     marks1 = float(input("Enter your marks in Maths : "))
#     marks2 = float(input("Enter your marks in Science : "))
#     marks3 = float(input("Enter your marks in English : "))
#     calculate_total = marks1 + marks2 + marks3
#     percentage = calculate_total / 3
#     def result():
#         if marks1 >= 33 and marks2 >= 33 and marks3 >= 33:
#             return "Pass"
#         else : 
#             return "Fail"

#     print("Student Name :",student_name)
#     print("Total Marks :",calculate_total)
#     print("Percentage :",percentage)
#     print("Result : ",rang )

# counter = 0
# pin = "1234"
# while counter < 3:
#     enter_pin = input("Enter your pin : ")
#     if enter_pin == pin:
#         print("Login Successful!")
#         break
#     else : 
#         counter += 1
#         print("Invalid pin,Try again!")
#         print("Remaning attepmts : ", 3- counter)

# 2. Number Counting
# Write a program that:
# - Takes a number from the user.
# - Prints all numbers from 1 to that number.
# - Prints the sum of all numbers.
# total = 0
# while True:
#     number = int(input("Enter number : "))
#     print(number)
#     total += number
#     print("Total : ", total)

#     ask = input("Do you want add more (yes/no) : ")
#     if ask == "yes":
#         continue
#     else :
#         print("Thank you !")
#         break

#Ternary operator
# num =2
# x = "Weekend" if num > 5 else "workday"
# print(x)
# num = 7
# x = "fri" if num == 5 else "sat" if num == 6 else "sun" if num == 7 else "weekday"
# print(x)
# num = 12
# x = "Abhishek" if num > 10  else "Not name"
# print(x)
# x = 5
# print(x > 0 and x < 10)
# x = 10
# print(x < 5 or x > 10)

# x = 21
# y = 4
# print("Modulus : ",x % y)
# print("Floor devision : ", x // y)
# print(x ** y)


# thislist = [10,20,30,40,50]
# print(thislist)
# print("Length : ",len(thislist))

# mylist = ['apple', 'banana', 'cherry']
# print(mylist[1])
# print(mylist[-1])

#range 
# thislist = ["apple","banana","cherry","orange","kiwi","melon","mango"]
# print(thislist[2:5])
# print(thislist[:4])
# print(thislist[2:])

#update item or element 2nd
#thislist = ["apple","banana","cherry","orange","kiwi","melon","mango"]
# thislist[1] = "blackcurrant"
# print(thislist)

#using range 
# thislist[1:3] = ["blackcurrant","watermelon"]
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist[1:3] = ["watermelon"]
# print(thislist)


#add item into list 
# thislist = ["apple","orange","banana","cherry"]
# print(len(thislist))
# thislist.insert(2,"watermelon")
# print(thislist)
# print(len(thislist))

#add itme into list 
# thislist = ["apple","banan","cherry"]
# thislist.append("orange")
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# tropical = ["mango", "pineapple", "papaya"]
# thislist.extend(tropical)
# print(thislist)

#remove by item or value 
# thislist = ["apple", "banana", "cherry"]
# thislist.remove("banana")
# print(thislist)

#using pop() delete last item
# thislist = ["apple", "banana", "cherry"]
# # thislist.pop()
# # print(thislist)

# #using by index 
# thislist.pop(1)
# print(thislist)

#fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = []

# for x in fruits:
#   if "a" in x:
#     newlist.append(x)

# print(newlist)

# newlist = [x for x in fruits if "a" in x]
# print(newlist)

# result = [x for x in range(10)]
# print(result)

# result = [x for x in range(10) if x > 5]
# print(result)
# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = [x.upper() for x in fruits]
# print(newlist)

# thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
# thislist.sort()
# print(thislist)

# thislist = [100, 50, 65, 82, 23]
# thislist.sort()
# print(thislist)

# Account Balance Checker
# - Ask the user to enter their account number.
# - Check whether the account exists.
# - Display the account holder's name and current balance.
# - If the account doesn't exist, display an appropriate error.
# import random
# account_details = {}
# initial_balance = 5000
# generate_account = random.randint(10000,99999)
# enter_fullname = input("Enter your name : ")
# print(f"Generated Account number : {generate_account}")
# check_account = int(input("Enter your account number : "))
# account_details[generate_account] = {
#                                       "Full Name" : enter_fullname,
#                                       "Balance "  : initial_balance
# } 
# while True:
#     check_account = int(input("Enter your account number : "))
#     if check_account == generate_account:
#         print("Account Details :",account_details)
#         print("Thank you for choosing!")
#         break
#     else : 
#         print("Account does not exist,Try another account !")
#   
#      continue

# user_input = input("Name : ")
# if user_input:
#     name = user_input
# else:
#     name = 'n/a'

# print(name)
# class Myclass:
#     x = 5
# p1 = Myclass()
# print(p1.x)

# class Students:
#     name = input("Enter your name : ")
#     age = input("Enter your age : ")
#     marks = float(input("Enter your marks : "))

# james = Students()

# class Person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age

# p1 = Person("Abhishek",25)

# print(p1.name)
# print(p1.age)


# class Person:
#     pass

# p1 = Person()

# p1.name = "Abhishek"
# p1.age = 25

# print(p1.name)
# print(p1.age)


# class Student:
#     def __init__(self,name,age=18):
#         self.name = name
#         self.age = age

# p1 = Student("James")
# p2 = Student("Abhishek",25)

# print(p1.name,p1.age)

# print(p2.name,p2.age)

# class Dog:
# 	def __init__(self,name,age):
# 		self.name = name
# 		self.age = age
# 	def bark(self,name,age):
# 		print(f"{name} says Woof!")

# # Create an object
# d1 = Dog("Buddy",3)




# # Call the bark method
# d1.bark("Buddy",23)

# class Car:
#     def __init__(self,company,model,year):
#         self.company = company
#         self.model = model
#         self.year = year

#     def car_info(self):
#         print(f"{self.company} : {self.model} : {self.year}")

# p1 = Car("Maruti","Eartiga",2016)

# p1.car_info()

# class Student:
# 	def __init__(self,name,grade):
# 		self.name = name
# 		self.grade = grade
	
# s1 = Student("Anna","A")
# print(s1.grade)
# s1.grade="B"
# print(s1.grade)


# class Person:
#     def __init__(self,name):
#         self.name = name

#     def greet(self):
#         print("Hello, my name is " + self.name)

# p1 = Person("James")
# p1.greet()
        
        
# class Calculator:
#     def add(self,a,b):
#         return a + b

#     def multiply(self,a,b):
#         return a * b

#     def division(self,a,b):
#         return a / b

# c1 = Calculator()
# print(c1.add(20,10))
# print(c1.multiply(20,10))
# print(c1.division(20,10))

# class Person():
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         self.age += 1
#         print("Age :", self.age)

# p1 = Person("Abhishek",25)

# p1.greet()
        
# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age

#   def celebrate_birthday(self):
#     self.age += 1
#     print(f"Happy birthday! You are now {self.age}")

# p1 = Person("Linus", 25)
# p1.celebrate_birthday()
# p1.celebrate_birthday()

# class  Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"{self.name}   ({self.age})"

# p1 = Person("Henry",25)

# print(p1)
        
# class Playlist:
#     def __init__(self,name):
#         self.name = name
#         self.song = []

#     def add_song(self,song):
#         self.song.append(song)
#         print(f"Added : {song}")

#     def remove_song(self,song):
#         if song in self.song:
#             self.song.remove(song)
#             print(f"Removed : {song}")

#     def show_song(self,song):
#         print(f"Playlist  {self.name}")
#         for song in self.song:
#             print(f"- {song}")

# my_playlist = Playlist("Favorites")
# my_playlist.add_song("Bohemian Rhapsody")
# my_playlist.add_song("Stairway to Heaven")
# my_playlist.show_songs()

# class Rectangle:
# 	def __init__(self,width,height):
# 		self.width = width
# 		self.height = height
# 	def area(self):
# 		return self.width * self.height
# r1 =Rectangle(5,3)
# print(r1.area())

# class Person:
#   def __init__(self, name):
#     self.name = name

#   def __str__(self):
#     return f"Person: {self.name}"

# p1 = Person("Emil")
# print(p1)

# i = 1
# while i < 6 :
#     print(i)
#     i += 1

# i = 1
# while i < 6 :
#     print(i)
#     if i == 3:
#         break
#     i += 1


# i = 1
# while i < 6 :
#     if i == 3:
#         break
#     i += 1
#     print(i)
    
# i = 1
# while i < 6 :
#     print(i)

#     if i == 3:
#         break
#     i += 1

# i = 0
# while i < 6:
#   i += 1
#   if i == 3:
#     continue
#   print(i)

# i = 1
# while i < 6:
#     print(i)
#     i += 1
# else :
#print("i is no longer less than 6")

# i = 0
# while i < 6 :
# 	i += 1
# 	if i == 3 :
# 		continue
# 	print(i)
	
#for loop practice 
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#     print(x)

# for x in "banana":
#     print(x)

# fruits = ["apple", "banana", "cherry","mango","orange","papaya"]

# # for x in fruits:
# #     if x == "mango":
# #         continue
# #     print(x)

# for x in fruits:
#     if x == "mango":
#         break
#     print(x)

# for x in range(6):
#     print(x)

# for x in range(10,15):
#     print(x)

# for x in range(2,6):
#     print(x)

# for x in range(2,15,3):
#     print(x)

# for x in range(6):
#     print(x)
# else :
#     print("Finally finished!")

# for x in range(6):
#   if x == 3: 
#     break
#   print(x)
# else:
#   print("Finally finished!")

# adj = ["red", "big", "tasty",]
# fruits = ["apple", "banana", "cherry","dark"]
# for x in adj:
#   for y in fruits:
#     print(x, y)

# for x in [0, 1, 2]:
#   pass

# class Student:
#     def __init__(self,student_name,roll_number,age,course):
#         self.student_name = student_name
#         self.roll_number = roll_number
#         self.age = age
#         self.course = course

#     def display_details(self):
#         print("      Student Information        ")
#         print("-" * 40)
#         print("Student name : ", self.student_name)
#         print("Roll number : ",self.roll_number)
#         print("Age :",self.age)
#         print("Course :",self.course)

# s1 = Student("Abhishek ","12345",25,"Maths")
# s1.display_details()

# class Rectangle:
#     def __init__(self,length,width):
#         self.length = length
#         self.width = width
        

#     def calculate_area(self):
#         print("Rectangle Details")
#         print("-" * 40)
#         print(f"Length : {self.length}")
#         print(f"Width : {self.width}")
#         print(f"Area : {self.length} * {self.width}")

#     def calculate_preimeter(self):
#         print(f"Perimeter : {2 * (self.length * self.width)}")


# c1 = Rectangle(10,20)
# c1.calculate_area()
# c1.calculate_preimeter()

# class Employee:
#     def __init__(self,employee_name,basic_salary):
#         self.employee_name = employee_name
#         self.basic_salary = basic_salary

#     def total_salary(self):
#         print(f"Employee Name : {self.employee_name}")
#         print(f"Basic Salary : {self.basic_salary}")
#         calculate_hra = (self.basic_salary * 20 ) / 100
#         calculate_da = (self.basic_salary * 10 ) / 100
#         total_salary = self.basic_salary + calculate_hra + calculate_da
#         print(f"HRA : {calculate_hra}")
#         print(f"DA : {calculate_da}")
#         print(f"Total salary : {total_salary}")

# e1 = Employee("Abhishek",50000)
# e1.total_salary()

# e2 = Employee("James", 30000)
# e2.total_salary()

# class Bankaccount:
#     def __init__(self,account_name,account_number,balance):
#         self.account_name = account_name
#         self.account_number = account_number
#         self.balance = balance
        

#     def account_details(self):
#         print(f"Account Holder : {self.account_name}")
#         print(f"Account number : {self.account_number}")
#         print(f"Initial balance : {self.balance}")

#     def deposit(self,deposit_amount):
#         if deposit_amount > 0 :
#             print(f"Deposit Amount : {deposit_amount}")
#             print("Deposit Successful!")
#             self.balance += deposit_amount
#         else : 
#             print("Invalid deposit amount!")

#     def withdraw(self,withdraw_amount):
#         if withdraw_amount > 0 and withdraw_amount <= self.balance:
#             print(f"Withdraw Amount : {withdraw_amount}")
#             print("withdraw  Successful!")
#             self.balance -= withdraw_amount
#         else : 
#             print("Insufficinet balance!")

#     def final_balance(self):
#         print(f"Available Balance: {self.balance}")

# a1 = Bankaccount("Abhishek",12345,5000)
# a1.account_details()
# a1.deposit(2000)
# a1.withdraw(1000)
# a1.final_balance()

# x = range(2,20,3)
# print(x)

# class Student:
#     def __init__(self,name,roll_number,marks):
#         self.name = name
#         self.roll_number = roll_number
#         self.marks = marks

#     def display_details(self):
#         print(f"Student Name : {self.name}")
#         print(f"Roll Number : {self.roll_number}")
#         print(f"Marks : {self.marks}")

#     def calculate_grade(self):
#         if self.marks >= 90:
#             print("Grade : A")
#         elif self.marks >= 89:
#             print("Grade : B")
#         elif self.marks >= 75:
#             print("Grade : C")
#         else :
#             print("Grade : D")

# student1 = Student("Abhishek","1234",85)
# student1.display_details()
# student1.calculate_grade()


# class BankAccount:
#     def __init__(self,name,account_number,balance):
#         self.name = name
#         self.account_number = account_number
#         self.balance = balance

#     def account_details(self):
#         print("Account Holder : ",self.name)
#         print("Account Number : ",self.account_number)
#         print("Initial Balance : ",self.balance)
#     def deposit(self,amount):
#         self.balance += amount
#         print("\nDeposited : ",amount)
#     def withdraw(self,amount):
#         if amount < self.balance:
#             self.balance -= amount
#             print("Withdrawn : ",amount)
#         else : 
#             print("Insufficient balance!")
#     def available_balance(self):
#         print("\nAvailable Balance :",self.balance)

# a1 = BankAccount("Abhishek","12344",5000)
# a1.account_details()
# a1.deposit(3000)
# a1.withdraw(2000)
# a1.available_balance()

# class ATM:
#     def __init__(self,pin,balance):
#         self.pin = pin
#         self.balance = balance
        

#     def main_menu(self):
#         self.transaction = []
#         print("Welcome to ATM")
#         attempts = 0
#         while attempts < 3:
#             enter_pin = input("Enter pin : ")
#             if enter_pin == self.pin:
#                 print("Login Successully!")
#                 print("1. Check Balance")
#                 print("2. Deposit")
#                 print("3. Withdraw")
#                 print("4. Transaction History")
#                 print("5. Exit")
#                 break
                
#             else : 
#                 print("Invalid pin!")
#                 attempts += 1
#                 print("Remaiming attempts : ", 3 - attempts)
                


#         while True:
#             choose = input("Enter your choice : ")
#             if choose == "1":
#                 print("Current : ",self.balance)
#             elif choose == "2":
#                 amount = float(input("Enter amount: "))
#                 self.balance += amount
#                 print("Deposited : ", amount)
#                 self.transaction.append(("Deposited ",amount))
#             elif choose == "3":
#                 amount = float(input("Enter amount: "))
#                 self.balance -= amount
#                 print("Withdrawn : ", amount)
#                 self.transaction.append(("Withdrawn ",amount))
#             elif choose == "4":
#                 self.transaction.append(("Available balance", self.balance))
#                 print(self.transaction)
#             else :
#                 choose == "5"
#                 break
#     def final_balance(self):
#         print("Available balance : ",self.balance)

# a1 = ATM("123",5000)
# a1.main_menu()
# a1.final_balance

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def final_result(self):
#         if self.marks >= 40 :
#             print(self.name,":",self.marks)
#             print("Pass")
#         else :
#             print(self.name,":",self.marks)
#             print("Fail")

# s1 = Student("Asha",78)
# s2 = Student("Ravi",32)

# s1.final_result()
# s2.final_result()

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def result(self):
#         status = "Pass" if self.marks >= 40 else "Fail"
#         print(f"{self.name}: {self.marks} - {status}")


# s1 = Student("Abhishek", 85)
# s2 = Student("Abhay", 35)
# s1.result()
# s2.result()


# class Bank:
#     def __init__(self,balance):
#         self.balance = balance

#     def deposit(self,amount):
#         self.balance += amount
#         print("Deposited :",amount)
#         print("Current balance :",self.balance)

#     def withdraw(self,amount):
#             if amount > self.balance:
#                  print("Insufficient balance!")
#             else :
#                 self.balance -= amount
#                 print("Withdrawn :",amount)
#                 print("Current balance :",self.balance)


# a1 = Bank(1000)
# a1.deposit(500)
# a1.withdraw(300)
    
    
# class Shopping_cart:
#     def __init__(self):
#         self.items = []

#     def add(self,name,price):
#         self.items.append((name,price))

#     def bill(self):
#         for name,price in self.items:
#             print(f"{name} : {price}")
#         #print("Total:",sum(price))

# a = Shopping_cart()
# a.add("pen",10)
# a.add("Milk",60)
# a.bill()
        
# n = 7 
# result = "Even" if n % 2 == 0 else "Odd"
# print(result)

#Buy 3 items at 40 each. Give 10% off if the total is above 100.
# first = 40
# second = 40 
# third = 40 

# total = first + second + third
# if total > 100:
#     discount = (total * 10 ) /100
#     final_total = total -discount
#     print("Final Total : ",final_total)
# else : 
#     final_total = total
#     print("Final Total : ",final_total)

    # n = 5
    # for x in range(11):
    #     print(n,"*", x ,"=", (n * x))
# total = 0
# for x in range(11):
#     total += x
# print(total)

#Count the vowels in "programming".
# count = 0
# for x in "programming":
#     if x == "a":
#         count += 1
#     elif x == "i":
#         count += 1
#     elif x == "o":
#         count += 1
#     elif x == "u":
#         count += 1
# print(count)


# reverse = 0
# for x in "python":

# def greeting():
#     return "Hello, warm welcome you!"

# message = greeting()
# print(message)

# def my_function(name):
#     print("Hello",name)

# my_function("Abhishek")


# def my_function(name = "friend"):
#   print("Hello", name)

# my_function()

# def my_function(animal, name):
#   print("I have a", animal)
#   print("My", animal + "'s name is", name)

# my_function(name = "Abhishek", animal="James")

# def add(x,y):
#     return x + y

# result = add(10,20)
# print(result)
# print(add(40,50))

# def my_function():
#   return ["apple", "banana", "cherry"]


# result = my_function()

# print(result[1])

# def my_function(*kids):
#   print("The youngest child is " + kids[1])

# my_function("Emil", "Tobias", "Linus")

# def my_function(*name):
#     print("Name of student " + name[3])

# my_function("Amit","Abhishek","James","Mukesh","sunil")

# def my_function(*args):
#   print("Type:", type(args))
#   print("First argument:", args[0])
#   print("Second argument:", args[1])
#   print("All arguments:", args)

# my_function("Emil", "Tobias", "Linus")

# def my_function(greeting,*names):
#     for name in names:
#         print(greeting,name)

# my_function("Hello", "Emil", "Tobias", "Linus")

# def my_function(**kid):
#   print("His last name is " + kid["lname"])

# my_function(fname = "Tobias", lname = "Refsnes")
# === BMI Calculator · annotated for the pyBegin playground ===
# A beginner-friendly walkthrough — original project by @sudipg4112001.

# Get the user's height and weight
# height = float(input("Your height in metres (e.g. 1.75): "))
# weight = float(input("Your weight in kilograms (e.g. 70): "))

# # Calculate BMI using the standard formula
# bmi = weight / (height ** 2)

# # Assign a category based on the BMI value
# if bmi < 18.5:
#     category = "Underweight"
# elif bmi < 25:
#     category = "Normal weight"
# elif bmi < 30:
#     category = "Overweight"
# else:
#     category = "Obese"

# # Display the result and category
# print()
# print(f"Your BMI is {bmi:.1f}")
# print(f"Category: {category}")

# class Student:
#     def __init__(self,name,rollnumber,marks):
#         self.name = name
#         self.rollnumber = rollnumber
#         self.marks = marks

#     def student_detail(self):
#         print("Student name : ",self.name)
#         print("Student roll number : ",self.rollnumber)
#         print("Student marks : ",self.marks)

#     def result(self):
#         if self.marks >= 40 :
#             print("Result : Pass")
#         else :
#             print("Result : Fail")

# s1 = Student("Abhishek","12345",85)
# s2 = Student("James","54321",35)

# s1.student_detail()
# s1.result()
# print("-" * 45) 
# s2.student_detail()
# s2.result()

# class ElectricityBill:
#     def __init__(self,customer_name,unit_consume):
#         self.customer_name = customer_name
#         self.unit_consume = unit_consume

#     def display_bill(self):
#         print("Customer name : ",self.customer_name)
#         if self.unit_consume <= 100 :
#             print(f"Consumed Units : {self.unit_consume}")
#             print(f"Bill : {self.unit_consume * 3}")    
#         elif self.unit_consume <= 200 :
#             print(f"Consumed Units : {self.unit_consume}")
#             print(f"Bill : {self.unit_consume * 5}")
#         elif self.unit_consume > 200 :
#             print(f"Consumed Units : {self.unit_consume}")
#             print(f"Bill : {self.unit_consume * 8}")  

# e1 = ElectricityBill("James", 100)
# e1.display_bill()
# e2 = ElectricityBill("Henry",200)
# e2.display_bill()
# e3 = ElectricityBill("Amit",300)
# e3.display_bill()
    
# class BankAccount:
#     def __init__(self,account_name,account_number,balance):
#         self.account_name = account_name
#         self.account_number = account_number
#         self.balance = balance

#     def deposit(self):
#         deposit_money = float(input("Enter deposit money : "))
#         self.balance += deposit_money
#         print("Deposited money : ",deposit_money)
#         print("Current Balance : ", self.balance)

#     def withdraw(self):
#         withdraw_money = float(input("Enter withdraw money : "))
#         self.balance -= withdraw_money
#         print("Withdraw money : ", withdraw_money)
#         print("Current Balance : ", self.balance)

#     def check_balance(self):
#         print("Available balance : ",self.balance)


# a1 = BankAccount("james","1234",5000)
# a1.deposit()
# a1.withdraw()
# a1.check_balance()

# class ATM:
#     transaction = []
#     def __init__(self,atm_pin,balance):
#         self.atm_pin = atm_pin
#         self.balance = balance
#         self.transaction = []

#     def verify_pin(self):
#         attempts = 0
#         while attempts < 3:
#             enter_pin = input("Enter pin : ")
#             if enter_pin != self.atm_pin:
#                 print("Invalid pin,please enter valid,Try again!")
#                 attempts += 1
#                 print(f"Remaining attempts : {3 - attempts}")
#             elif enter_pin == self.atm_pin:
#                 print("Login successfully!")
#                 return True
#         print("ATM is Locked!")
#         return False

#     def deposit(self):
#         deposit_amount = float(input("Enter deposit amount : "))
#         self.balance += deposit_amount
#         print("Deposited amount : ",deposit_amount)
#         print("Current balance : ", self.balance)
#         self.transaction.append(f"Deposited : {deposit_amount}")

#     def withdraw(self):
#         withdraw_amount = float(input("Enter withdraw amount : "))
#         self.balance -= withdraw_amount
#         print("Withdrawn amount : ",withdraw_amount)
#         print("Currente balance : ",self.balance)
#         self.transaction.append(f"Withdrawn : {withdraw_amount}")

#     def check_balance(self):
#         print(f"Available balance : {self.balance}")
#         self.transaction.append(f"Available balance : {self.balance}")
#         print(self.transaction)

# a1 = ATM("1234",5000)
# a1.verify_pin()
# a1.deposit()
# a1.withdraw()
# a1.check_balance()

# class ShoppingCart:

#     def __init__(self):
#         self.cart = {}

#     def add_products(self,product_name,product_price):
#         self.cart[product_name] = product_price
#         print(f"{product_name} has added!")
#         print(self.cart)

#     def remove_product(self,remove_item):
#         if remove_item in self.cart:
#             self.cart.pop(remove_item)
#             print(f"{remove_item} has removed!")

#     def display(self):
#         print(self.cart)

#     def discount(self):
#         sum = 0
        


# p = ShoppingCart()   
# p.add_products("Laptop",40000)
# p.add_products("Mobile",20000)


#Practice stack 
# Operation	Meaning
# push()	Add an element
# pop()	Remove the top element
# peek()	See the top element
# is_empty()	Check whether stack is empty

# stack = []

# stack.append(10)
# stack.append(20)
# stack.append(30)

# print(stack)

# stack.pop()
# print(stack)

#Empyt stack
# stack = []

# #add element
# stack.append(10)
# stack.append(20)
# stack.append(30)
# stack.append(40)

# print(stack)

# #print top element
# stack.pop()
# print(stack)

# class Stack:
#     def __init__(self):
#         self.items = []

#     def push(self,value):
#         self.items.append(value)

#     def pop(self):
#         if len(self.items) == 0:
#             print("Stach is empty")
#         else:
#             return self.items.pop()

#     def display(self):
#         print("Stack : ",self.items)

# s = Stack()

# s.push(10)
# s.push(20)
# s.push(30)
# s.push(40)

# s.pop()

# s.display()

# stack = []

# def push(val):
#     stack.append(val)

# push(10)
# push(20)
# push(30)

# result = push(val=10)
# print(result)

# stack = []
# def push(val):
#     stack.append(val)

# def pop():
#     val = stack[-1]
#     del stack[-1]
#     return val

# push(3)
# push(2)
# push(1)
# print(pop())
# print(pop())
# # print(pop())

# class Stack:
#     def init(self):
#         print("hi")

# stack_object = Stack()


# class Stack:
#     def __init__(self):
#         self.__stack_list = []

# obj = Stack()

# print(len(obj.__stack_list))


# marks = [20,30,40]

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def average(self):
#         return sum(self.marks) / len(self.marks)


# def main_function(name,marks):
#     s = Student(name,marks)
#     print(s.name)
#     print(s.average())


# main_function(name ="Abhishek",marks= [90,80,70,30])

# class Student:
#     def __init__(self,name,m1,m2,m3):
#         self.name = name
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3

#     def total_marks(self):
#         self.total = self.m1 + self.m2 + self.m3

#     def average(self):
#         self.avg = (self.m1 + self.m2 + self.m3) / 3

#     def details(self):
#         print("Student name : ", self.name)
#         print("Marks : ",self.m1,self.m2,self.m3)
#         print("Total : ", self.total)
#         print("Average : ",self.avg)
        

    
# s = Student("Rahul",80,75,90)
# s.total_marks()
# s.average()
# s.details()

    
# class BankAccount:
#     def __init__(self,name,balance):
#         self.name = name 
#         self.balance = balance

#     def deposit(self,amount):
#         self.balance += amount
#         print("Deposited amount : ", amount)
#         print("Current balance : ",self.balance)

#     def withdraw(self,amount):
#         while True:
#             if amount > self.balance:
#                 print("Insufficient balance")
#                 break
#             else :
#                 self.balance -= amount
#                 print("Withdrawn amount : ",amount)
#                 print("Current balance : ",self.balance)
#                 break

#     def check_balance(self):
#         print("Available balance : ", self.balance)

# account = BankAccount("James",1000)
# print("Account holder : ",account.name)
# account.deposit(500)
# account.withdraw(2000)
# account.withdraw(300)
# account.check_balance()

# class ShoppingCart:
#     def __init__(self):
#         self.cart = {}

#     def add_products(self,product_name,price):
#         self.cart[product_name] = price

#     def remove_product(self,remove_product):
#         del self.cart[remove_product]

#     def calculate_total(self):
#         total = 0
#         for value in self.cart.values():
#             total += value
#         return  total
        
#     def calculate_discount(self):
#         total = self.calculate_total()
#         if total > 5000:
#             discount = (total * 10) / 100
#             return discount
#         else : 
#             return 0


#     def display(self):
#         print("Shopping Cart")
#         print("-" * 30)
#         for key,value in self.cart.items():
#             print(key," " * 10,value)
#         print("-" * 30)
#         print("Total : ",self.calculate_total())
#         print("Discount : ",self.calculate_discount())
#         print("Final Amount : ", self.calculate_total() - self.calculate_discount())

        


# c = ShoppingCart()
# c.add_products("Tablet", 20000)
# c.add_products("Laptop",40000)
# c.add_products("Mobile",30000)
# c.add_products("Tv", 20000)
# c.add_products("Frize",50000)

# c.remove_product("Mobile")
# c.display()

# class ElectricityBill:
#     def __init__(self,name,units):
#         self.name = name
#         self.units = units

#     def calculate_bill(self):
#         pass


#     def display(self):
#         remaining_unit = self.units - 200

#         print("Customer : ",self.name)
#         print("Units consumed : ",self.units)
#         print("First 100 Units: 300")
#         print("Next 100 Units: 500")
#         print("Remaining Units: ",remaining_unit * 8)
#         print("Total bill : ", (300 + 500 + remaining_unit * 8))
        
# e = ElectricityBill("Henry", 300)
# e.display()

# fruits = ["apple","banana","cherry"]
# print(fruits)

# thislist = ["apple", "banana", "cherry", "apple", "cherry"]
# print(thislist)
# print(f"Length : ",len(thislist))

#fruits = ["apple","banana","cherry","orange","mango","kiwi","melon"]
#print(fruits[2:5])
# print(fruits[:4])
# print(fruits[2:])
# print(fruits[-4:-1])

# if "cherr" in fruits:
#     print("Yes")
# else :
#     print("no")

# thislist = ["apple", "banana", "cherry"]
# thislist[1] = "orange"
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist[1:3] = ["watermelon"]
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist[1:2] = ["blackcurrant", "watermelon"]
# print(thislist)

#insert 
# thislist = ["apple", "banana", "cherry"]
# thislist.insert(2, "watermelon")
# print(thislist)

# mylist = ["apple","banan","cherry"]
# #mylist[0] = "kiwi"
# print(mylist)
# mylist.insert(1,"melon")
# print(mylist)

# thislist = ["apple", "banana", "cherry"]
# thislist.append("mango")
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# tropical = ["mango", "pineapple", "papaya"]
# thislist.extend(tropical)
# print(thislist)
# thislist = ["apple", "banana", "cherry"]
# thistuple = ("kiwi", "orange")
# thislist.extend(thistuple)
# print(thislist)

# fruits = ["apple","orange","mango","cherry","melon","banana","kiwi"]
# print(len(fruits))
# fruits.remove("mango")
# print(len(fruits))
# print(fruits)
#fruits = ["apple","orange","mango","cherry","melon","banana","kiwi"]
# fruits.pop(1)
# print(fruits)
# del fruits[2]
# print(fruits)

# thislist = ["apple", "banana", "cherry"]
# result = [x for x in thislist]
# print(result)

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# # newlist = [x for x in fruits if "a" in x]
# # print(newlist)
# newlist = [x for x in fruits if x != "apple"]
# print(newlist)

# n = [x for x in range(10)]
# print(n)

# n = [x for x in range(10)  if x > 5 ]
# print(n)
# fruits = ["apple","mango","cherry"]
# n = [x.upper() for x in fruits]
# print(n)

# mylist = [10,30,40,90,50,20,60]
# # mylist.sort()
# # print(mylist)
# mylist.sort(reverse=True)
# print(mylist)

# class Person:
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

#     def display(self,baisc_salary):
#         print("Basic salary :",baisc_salary)

# p = Person("Amit",70000)
# print(p.name)
# p.display(20000)
# print(p.display(30000))

# class Person:
#     def __init__(self,fname,lname):
#         self.fname = fname
#         self.lname = lname

#     def display(self):
#         print(self.fname)
#         print(self.lname)


# class Student(Person):
#     def __init__(self, fname, lname):
#         super().__init__(fname, lname)

# s = Student("Aabhi","james")
# s.display()
        
# class Animal:
#     def __init__(self,name):
#         self.name = name 

#     def speak(self):
#         print(self.name)


# class Dog(Animal):
#     pass

# d1 = Dog("Rex")
# d1.speak()

# class Car:
#   def __init__(self, brand, model):
#     self.brand = brand
#     self.model = model

#   def move(self):
#     print("Drive!")

# class Boat:
#   def __init__(self, brand, model):
#     self.brand = brand
#     self.model = model

#   def move(self):
#     print("Sail!")

# class Plane:
#   def __init__(self, brand, model):
#     self.brand = brand
#     self.model = model

#   def move(self):
#     print("Fly!")

# car1 = Car("Ford", "Mustang")       #Create a Car object
# boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
# plane1 = Plane("Boeing", "747") 

# car1.move()

# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.__age = age

#   def get_age(self):
#     return self.__age

# p1 = Person("Tobias", 25)
# print(p1.get_age())


# class Person:
#   def __init__(self, name, salary):
#     self.name = name
#     self._salary = salary # Protected property

# p1 = Person("Linus", 50000)
# print(p1.name)
# print(p1._salary) # Can access, but shouldn't

# thisdict = {
#     "brand" : "maruti",
#     "model" : "fronx",
#     "year"   : 2022
# }

# # print(thisdict)
# print(thisdict["model"])
# print(len(thisdict))

# thisdict = {
#     "brand" : "ford",
#     "electric" : False,
#     "year" : 1964,
#     "colors" : ["red","white","blue"]
# }

# print(thisdict)
#x = thisdict.keys()
#x = thisdict.values()
# x = thisdict.get("brand")
# print(x)

# car = {
# "brand": "Ford",
# "model": "Mustang",
# "year": 1964
# }

# car["color"] = "white"

# print(car)

# thisdict = {
#         "brand": "Maruti",
#         "model" : "wagnor",
#         "year"  : 2019,
#         "color"  : "yellow"
# }

# thisdict.pop("year")
# print(thisdict)
#print all the keys
# for x in thisdict:
#     print(x)

# #print all the values
# for x in thisdict:
#     print(thisdict[x])

# for x ,y in thisdict.items():
#     print(x,y)
# units = 250
 
# total = 0
# if units <= 100:
#     #units -= 100
#     total = 100 * 5
# elif units >= 200:
#     units -= 100
#     total = (100 * 5) + (units - 100) * 7
# else : 
#     total = (100 * 5) + (100 * 7) + (units - 200) * 10
# print("Total : ",total)



