#Account Creation
def account_creation():
    print("Operation chosen: Account Creation")



#Main Menu
def welcome_menu():
    print("Welcome to Bank Simulator Project!!")
    print("   ")
    print("1. Account creation")
    print("2. Login")
    print("3. Help & Feedback")    
    print("4. Exit")
    print("   ")
    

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