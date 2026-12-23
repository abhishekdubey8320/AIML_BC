global accounts_list
accounts_list = {}
#Account Creation
def account_creation():
    import random
   
    global full_name
    global email_id
    global age
    global account_details
    global account
    global security_pin
    global initial_balance
    initial_balance = 5000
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
        elif ".com" not in email_id:
            print("Invalid email id,Try Again!")

        else :
            break
    age = int(input("Enter your age : "))
    security_pin = input("Enter securrity pin : ")

    def generate_account_number():
        account_number = random.randint(100000,999999)
        
        return account_number

    #accounts_list["account_store"]= generate_account_number()
    account  = generate_account_number()
    
    print("Your account is created now, Please note down your account number and remember you Security Pin.")
    print("Account Number : ", account)
    print("---------------------------------------------------------")
    print("---------------------------------------------------------")
    
    #Store account details 
    def create_account(name, balance):
        account_number = generate_account_number()

        accounts_list[account_number] = {
            "name": name,
            "balance": initial_balance
        }

    accounts_list[account] = {
                               "name" : full_name,
                               "balance" : 5000,
                               "pin"     : security_pin,
                               "history" : []
}
    
    account_details["Full Name"] = full_name
    account_details["Contact Number"] = contact_number
    account_details["Email Id"] = email_id
    account_details["Age"] = age
    account_details["Account Number"] = account
    #print("Account Details : ", account_details)
    print("Account Details : ")
    for key,value in account_details.items():
        print(key,":",value)
    account_details["Security Pin"] = security_pin
    return account_details

    
def login(account_details):
    #pass
    from datetime import datetime
    global current_datetime
    current_datetime = datetime.now()
    current_datetime = current_datetime.strftime("%d-%m-%Y  %H:%M:%S")
    global current_balance
    global initial_balance
    global statement
    global transaction_history
    transaction_history = []
    statement = {}
    while True:
        try :
            print("Operation chosen: Login")
            print("Please enter you Account number and Security Pin to Login:")
            account_number_login = int(input("Enter your Account Number : "))
            pin = input("Enter your pin : ")
            #if (account_number_login == str(account_details["Account Number"]) and pin == account_details["Security Pin"]):
            # 
            if account_number_login in accounts_list and accounts_list[account_number_login]["pin"] == pin:

                logged_account = account_number_login

                print("Login successful!")

                current_balance = accounts_list[logged_account]["balance"]

                break
            else : 
                print("Invalid account number or pin!")
                #continue
        except :
            print("Enter correct account number !")
    print("---------------------------------------------------------")
    
    
    while True:
        print("---------------------------------------------------------")
        print("Account Dashbaord : ")
        print("1. Deposit Money")
        print("2. Withdraw money")
        print("3. Transfer money")
        print("4. Check Account Balance")
        print("5. Account Statement")
        print("6. Update User details")
        print("7. Change PIN ")
        print("8. Service requests ")
        print("9. Logout ")
        choose = input("Please choose an option based on what you need to do (1-9): ")
        if choose == "1":
            print("---------------------------------------------------------")
            print("Operation chosen: Deposit ")
            enter_deposit_amount = float(input("Enter deposit amount : "))
            #current_balance = initial_balance +  enter_deposit_amount
            current_balance += enter_deposit_amount

            accounts_list[logged_account]["balance"] = current_balance
#             transaction_history.append({
#                 "Date" : current_datetime,
#                 "Type" : "Deposit",
#                 "Amount" : enter_deposit_amount
# })
            accounts_list[logged_account]["history"].append({
                    "Date": datetime.now().strftime("%d-%m-%Y"),
                    "Time": datetime.now().strftime("%H:%M:%S"),
                    "Type": "Deposit",
                    "Amount": enter_deposit_amount
                })
            print("Deposit successfully!")
            print(f"Deposit Amount : {enter_deposit_amount}")
            print(f"Current Balance : {current_balance}")
            continue
        elif choose == "2":
            print("---------------------------------------------------------")
            print("Operation chosen: Withdraw money")
            enter_withdraw_amount = float(input("Enter withdrawal amount : "))
            #current_balance -= enter_withdraw_amount
            current_balance -= enter_withdraw_amount

            accounts_list[logged_account]["balance"] = current_balance
            # transaction_history.append({
            #                 "Date" : datetime.now(),
            #                 "Type" : "Withdwar",
            #                 "Amount" : enter_withdraw_amount
            # })
            accounts_list[logged_account]["history"].append({
                "Date": datetime.now().strftime("%d-%m-%Y"),
                "Time": datetime.now().strftime("%H:%M:%S"),
                "Type": "Withdrawal",
                "Amount": enter_withdraw_amount
            })
            print("Withdraw successfully!")
            print(f"Withdraw Amount : {enter_withdraw_amount}")
            print(f"Current Balance : {current_balance}")
        
        elif choose == "3":
            print("---------------------------------------------------------")
            print("Operation chosen: Transfer money")
            # while True:
            #     enter_transfer_account = input("Enter account number to transfer money : ")
            #     #if enter_transfer_account == accounts_list["account_store"]:
            #     transfer_amount = float(input("Enter transfer amount : "))
            #     if transfer_amount <= current_balance:
            #         current_balance -=transfer_amount
            #         transaction_history.append({
            #                         "Date" : datetime.now(),
            #                         "Type" : "Transfer",
            #                         "Amount" : transfer_amount
            #         })
            #         print("Transfer successfully!")
            #         print(f"Transfer Amount : {transfer_amount}")
            #         print(f"Current Balance : {current_balance}")
            #         break

            #     else : 
            #         print("Insufficient balane!")
            #         continue
            #     # else : 
            #     #     print("Account number does not exist")   
            #     #     continue 
            logged_account = account_number_login
            current_balance = accounts_list[logged_account]["balance"]
            global recevier_account
            recevier_account = int(input("Enter account number to transfer money : "))
            if recevier_account in accounts_list:
                transfer_amount = float(input("Enter transfer amount : "))
                if transfer_amount > 0 and transfer_amount <= accounts_list[logged_account]["balance"]:
                    # Deduct money from sender    
                    accounts_list[logged_account]["balance"] -= transfer_amount
                    # Add money to receiver
                    accounts_list[recevier_account]["balance"] += transfer_amount
                    accounts_list[logged_account]["history"].append({
                        "Date" : current_datetime,
                        "Type" : "Transfer",
                        "Amount" : transfer_amount,
                                               })
                    accounts_list[recevier_account]["history"].append({
                            "Date": datetime.now(),
                            "Type": "Credit",
                            "Amount": transfer_amount,
                            "Details": f"Received from {accounts_list[logged_account]['name']}"
            })

                    current_balance = accounts_list[logged_account]["balance"]
                    print("Transfer successful!")
                    print("Your balance:", current_balance)
                else:
                    print("Invalid amount or insufficient balance!")

            else:
                print("Receiver account does not exist!")   
                    
        elif choose == "4":
            print("---------------------------------------------------------")
            print("Operation chosen: Check Account Balance")
            print(f"Available Balance : {current_balance}")
        elif choose == "5":
             print("---------------------------------------------------------")
             print("Operation chosen: Account Statement")
             print("Date       Type       Amount")
             print("-----------------------------------")
            #  for transaction in transaction_history:
            #      print(
            #          transaction["Date"],
            #          transaction["Type"],
            #          transaction["Amount"])
             history = accounts_list[logged_account]["history"]
             for transaction in history:

                print(
                        transaction["Date"],
                        transaction["Type"],
                        transaction["Amount"],
                        
                    )
            
             

            #  statement["Initial Balance"] = initial_balance
            #  statement["Deposit"] = enter_deposit_amount
            #  statement["Withdraw"] = enter_withdraw_amount
            #  statement["Current Balance"] =current_balance
            #  statement["Transfer Money"] = transfer_amount
            #  for key, value in statement.items():
            #      print(key,":   ",value)
        elif choose == "6":
            print("---------------------------------------------------------")
            print("Operation chosen: Update User details")
            update_full_name = input(f"Enter updated fullname ({full_name}) : ")
            update_contact_number = input("Enter updated mobile number : ")
            update_email_id = input("Enter updated email id : ")
            update_age = input("Enter updated age : ")
            account_details["Full Name"]  = update_full_name
            account_details["Contact Number"]  = update_contact_number
            account_details["Email Id"]  =  update_email_id
            account_details["Age"] = update_age
            print("Your account detail has been updated!")
            print("Updated Account Details : ")
            for key,value in account_details.items():
                print(key,": ",value)

            
        elif choose == "7":
            print("---------------------------------------------------------")
            print("Operation chosen: Change PIN")
            update_pin = input("Enter your pin for update :" )
            account_details["Security Pin"] =  update_pin
            print("Account pin has been updated!")
            
            pass
        elif choose == "8":
            print("---------------------------------------------------------")
            print("Operation chosen: SERVICE REQUESTS")
            print("1.Request Account Statement")
            print("2.Check Service Request Status")
            print("3.Update Residential Address")
            print("4.Request Account Closure")
            
        elif choose == "9":
            print("Logout Successfully,Thank you for choosing!")
            break
        
        else : 
            print("Invalid options selected,Try Again!")
            continue




#Main Menu
def welcome_menu():
    account_details = {}
    
    while True:
        print("---------------------------------------------------------")
        print("---------------------------------------------------------")
        print("Welcome to Bank Simulator Project!!")
        print("-----------------------------------")
        print("1. Account creation")
        print("2. Login")
        print("3. Help & Feedback")    
        print("4. Exit")
        print("-----------------------------------")
        options = input("Please choose an option based on what you need to do: ")
        if options.isnumeric():
            if options == "1":
                print("---------------------------------------------------------")
                print("---------------------------------------------------------")
                account_details = account_creation()
                continue
            elif options == "2":
                if account_details:
                    print("Please create an account first!")
                    login(account_details)
                    continue
                else : 
                    login(account_details)
                    continue

            elif options == "3":
                print("---------------------------------------------------------")
                print("---------------------------------------------------------")
                print("                HELP & FEEDBACK              ")
                while True:
                    print("-" * 65)
                    print("1.Ask  Questions")
                    print("2.Banking Services Help")
                    print("3.Feedback")
                    print("4.Contact Customer Support")
                    print("5.Back Main menu")
                    options_helpfeedback = input("Choose the options for Help & Feedback (1-5) : ")
                    if options_helpfeedback == "1":
                        print("-" * 65)
                        print("   Ask  Questions   ")
                        ask_question = input("Write your question : ")
                        print("You will be notified the answer for this,Thank you!")
                    elif options_helpfeedback == "2":
                        print("-" * 65)
                        print("      Banking Services Help        ")
                        print("1.Cheque book issue")
                        print("2.ATM issue")
                        print("3.ATM block")
                        print("4.Apply for FD")
                        print("5.Apply for RD")
                    elif options_helpfeedback == "3":
                        enter_feedback = input("Give your feedback for better services : ")
                        print("Thank you for giving valuable feedback, we will work on it !")
                    elif options_helpfeedback == "4":
                        print("-" * 65)
                        print("       Contact Customer Support        ")
                        print("Contact Number : 98383838383/8383838383")
                        print("Email : test123@gmail.com")
                    elif options_helpfeedback == "5":
                        break
                    else :
                        print("-" * 65)
                        print("Invalid input,Enter between (1 to 5)!")
                        continue

            elif options == "4":
                print("Thanks you choosing this!")
                break      
            else:
                print("Invalid option! Please choose a valid option.")
                continue
        else :
            print("Please enter numbers only!")
            continue
    
    

welcome_menu()


