#check numeric values 
#while True:

    # options = input("Please choose an option based on what you need to do: ")

    # if options.isnumeric():
    #     print("Valid numeric input")
    #     break
    # else:
    #     print("Please enter numbers only")
    #     continue
#======================================================================================

# while True:
#     contact_number = input("Enter phone number : ")

#     if len(contact_number) > 10 or len(contact_number) < 10:
#         print("Invalid")
#         continue
#     else :
#         print("Valid")
#         break
#=====================================================================================

# def account_creation():
#     account_details = {}
#     pin = input("Enter your pin : ")

#     account_details["pin"] = pin
#     return account_details



# def login():
    
#     enter_pin = input("Enter your pin : ")
#     if enter_pin == pin :
#         print("logged in successfully!")

# def account_creation():
#     account_details = {}

#     pin = input("Enter your PIN: ")

#     account_details["Pin"] = pin

#     return account_details


# def login(account_details):

#     enter_pin = input("Enter your PIN: ")

#     if enter_pin == account_details["Pin"]:
#         print("Logged in successfully!")
#     else:
#         print("Incorrect PIN!")


# # Main program
# result = account_creation()

# login(result)

# def account_creation():
#     account_details = {}
#     import random
#     account_number = random.randint(10000,99999)
#     pin = input("Enter pin : ")
    
#     account_details["Account"] = account_number
#     account_details["Securityp"] = pin
#     print("Account number : ", account_number)
#     return account_details

# def login(account_details):
#     while True:
#         account_number_login = input("Enter account number : ")
#         enter_pin = input("Enter pin : ")
#         if (account_number_login == str(account_details["Account"]) and enter_pin == account_details["Securityp"]):
#             print("Loggedin successfully")
#             break
#         else : 
#             print("Invalid credentails!")
#             continue
        




# def menu():
#     account_details = {}
#     while True:
#         print("Select options below : ")
#         print("1. Account Creation")
#         print("2. Login")
#         options = input("Select options : ")
#         if options == "1":
#              account_details = account_creation()
#              continue
#         elif options == "2":
#             if account_details:
#                 login(account_details)
#             else:
#                 print("Please create an account first!")
#         else:
#             break
# menu()
#=============================================================================
# def greet():
#     import random
#     global account_number
#     account_number = random.randint(10000,99999)
#     global security_pin
#     security_pin = input("Enter pin : ")
#     print(f"Account Number : {account_number}")


# def login():
#     enter_account = int(input("Enter account number : "))
#     enter_pin = input("Enter pin number : ")

#     if enter_account == account_number and enter_pin == security_pin :
#         print("Logged in successful")
#     else : 
#         print("Invalid!")

# def menu():
#     while True:
#         choose = input("Enter oprions : ")
#         if choose == "1":
#             greet()
#             continue
#         elif choose == "2":
#             login()
#             break
#         else: 
#             print("Seelect wrong!")

# menu()

# print("-" * 75)

# class Parent:
#     def __init__(self,firstname,lastname):
#         self.firstname = firstname
#         self.lastname = lastname

#     def main(self):
#             print("First name : ",self.firstname)
#             print("Last name : ",self.lastname)

#     def display(self):
#          print("Hello")


# class Child(Parent):
#     def __init__(self, firstname, lastname):
#         super().__init__(firstname, lastname)

# c = Child("Abhishek","Dubey")
# c.main()
# c.display()
# class Parent:
#     def __init__(self,fname,lname):
#         self.fname = fname
#         self.lname = lname

#     def display(self):
#       print("hello")


# class Child(Parent):
#     def __init__(self,fname,lname):
#         super().__init__(fname,lname)


#     def greet():
#         print("Hello,child class !")


# c = Child("Abhishek","Dubey")
# c.display()
# print(c.fname)

class Parent:
    def car(self):
        print("Parent has a car")


class Child(Parent):
    def bike(self):
        print("child has a bike")

c = Child()
c.car()

