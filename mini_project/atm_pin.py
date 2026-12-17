class Atm:
    global pin 
    pin = "1234"
    global initial_balance
    global check_balance
    initial_balance = 5000
    def __init__(self):
        pass
        

    def verify_pin(self):
        print("Welcome to ATM")
        enter_pin= input("Enter your pin : ")
        if enter_pin == pin:
            print("Login Successful!")
            while True:
                print("1. Check Balance")
                print("2. Deposit")
                print("3. Withdraw")
                print("4. Exit")
                enter_choice = input("Enter your choice : ")
                if enter_choice == "1":
                    check_balance = initial_balance
                    print("Check Balance : ",check_balance)
                    
                elif enter_choice == "2":
                    deposit_amount = float(input("Enter deposit amount : "))
                    check_balance += deposit_amount
                    print("Deposit Amount : ", deposit_amount)
                    print("Current Balance :",check_balance)
                elif enter_choice == "3":
                    withdraw_amount = float(input("Enter withdraw amount : "))
                    check_balance -= withdraw_amount
                    print("Withdraw Amount : ", withdraw_amount)
                    print("Current Balance :",check_balance)
                else :
                    enter_choice = "4"
                    print("Thank you for choosing!")
                    break

        else : 
            print("Wrong pin !")

ac = Atm()
ac.verify_pin()