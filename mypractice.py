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

class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

    def check_balance(self):
        print("Account Holder :", self.name)
        print("Available balance :",self.balance)

    def deposit(self,amount):
        self.balance += amount
        print("Deposit amount : ", amount)
        print("New Balance :",self.balance)


account1 = BankAccount("Abhishek",10000)
account1.check_balance()

account1.deposit(2000)
account1.check_balance()
    