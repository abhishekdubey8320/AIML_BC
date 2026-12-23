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

