class Bank_details:
    import random
    global account_details
    account_details = {}
    def __init__(self):
        pass
    def menu(self):
        while True :
            print("-" * 50)
            print("Welcome to Bank Simulator Project!!")
            print("1. Account creation")
            print("2. Login")
            print("3. Help & Feedback")
            print("4. Exit")
            chosse = input("Please choose an option based on what you need to do: ")
            print("-" * 50)
            print("-" * 50)
            if chosse == "1":
                print("Operation chosen: Account Creation")
                print("In order to create an Account for you, please enter below details:")
                full_name = input("Full Name : ")
                contact = input("Contact : ")
                email = input("Email : ")
                address = input("Address : ")
                seccurity_pin = input("Security Pin : ")
                print("Your account is created now, Please note down your account number and remember you Security Pin.")
                account_number = self.random.randint(10000,99999)
                print(f"Account Number : ",account_number)
            elif chosse == "2":
                print("Operation chosen: Login")
                self.login()
                pass
            elif chosse == "3":
                print("Operation chosen: Help & Feedback")
                pass
            elif chosse == "4":
                print("Thank you for choosing!")
                break
                

class Operations(Bank_details):
    def __init__(self):
        super().__init__()

    def login(self):
        print("Please enter you Account number and Security Pin to Login:")
        enter_account_number = input("Account Number : ")
        enter_security_pin = input("Security Pin : ")

a1 = Operations()
a1.menu()
