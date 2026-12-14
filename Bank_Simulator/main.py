#Account Creation
def account_creation():
    import random
    account_details = {}
    print("Operation chosen: Account Creation")
    print("In order to create an Account for you, please enter below details:")
    full_name = input("Enter your full name : ")
    while True :
        contact_number = input("Enter your contact number : ")
        if len(contact_number) > 10 or len(contact_number) < 10:
            print("Invalid phone number,Try Again!")
        else : 
            break
    while True:
        email_id  = input("Enter your email id : ")
        if "@" not in email_id:
            print("Invalid email id,Try Again!")
        else :
            break
    age = int(input("Enter your age : "))
    security_pin = input("Enter securrity pin : ")

    def generate_account_number():
        account_number = random.randint(100000,999999)
        return account_number
    
    account  = generate_account_number()
    print("Your account is created now, Please note down your account number and remember you Security Pin.")
    print("Account Number : ", account)
    print("---------------------------------------------")
    
    #Store account details 
    account_details["Full Name"] = full_name
    account_details["Contact Number"] = contact_number
    account_details["Email Id"] = email_id
    account_details["Age"] = age
    account_details["Account Number"] = account
    #print("Account Details : ", account_details)
    print("Account Details : ")
    for key,value in account_details.items():
        print(key,":",value)





#Main Menu
def welcome_menu():
    
    print("Welcome to Bank Simulator Project!!")
    print("------------------------------------------")
    print("1. Account creation")
    print("2. Login")
    print("3. Help & Feedback")    
    print("4. Exit")
    print("------------------------------------------")
    
    

    while True:
        options = input("Please choose an option based on what you need to do: ")
        
        
        if options.isnumeric():
            if options == "1":
                print("---------------------------------------------------------")
                print("---------------------------------------------------------")
                account_creation()
                break
            elif options == "2":
                print("Login Selected!")
                break
            else:
                print("Invalid option! Please choose a valid option.")
                continue
        else :
            print("Please enter numbers only!")
            continue
    
    

welcome_menu()
