
# def show_balance():
#     print(f"Your balance is {balance}")

# def deposit():
#     amount = float(input("Enter an amount to be deposited : "))
#     if amount < 0 :
#         print("This is a not valid amount ")
#     else :
#         return amount

# def withdraw():
#     pass

# balance = "0"
# is_running = True

# while is_running:
#     print("------Bankink Programm--------")
#     print("1.Show Balance")
#     print("2.Deposit")
#     print("3.Withdraw")
#     print("4.Exit")

#     choice = input("Enter your choice (1-4) : ")
#     if choice == "1":
#         show_balance()
#     elif choice == "2":
#         balance += str(deposit())
#     elif choice == "3":
#         withdraw()
#     elif choice == "4":
#         is_running = False
#     else:
#         print("That is not a valid choice")
# print("Thank you for choosing this!")

# . Cash Deposit
# - Ask the user how much money they want to deposit.
# - Accept only positive amounts.
# - Update the account balance.
# - Display the updated balance.
# global balance
# def deposit():
    
#     balance = 0
#     while True:
#         deposit_amount = float(input("How much money you want to deposit : "))
#         if deposit_amount > 0 :
#             balance += deposit_amount
#             print("Deposit amount : ",deposit_amount)
#             print("Current balance : ",balance)
#             return balance
#         else : 
#             print("You have entered wrong amount,Try again!")
#             continue
#         print("Updated balance : ",balance)

# deposit()

# # Cash Withdrawal
# # - Ask for the withdrawal amount.
# # - Check whether the amount is positive.
# # - Check whether sufficient balance is available.
# # - Deduct the amount and display the remaining balance.
# global balance
# def withdraw():
#     balance = 8000
#     while True:
#         withdrawal_amount = float(input("Enter your withdrawal amount : "))

#         if  withdrawal_amount > balance:
#             print("Insufficient balance")
        
#         elif withdrawal_amount > 0 :
#             balance -= withdrawal_amount
#             print("Current balane : ",balance)
#             break
#         else : 
#             print("Invalid input !")
# withdraw()

# PIN Verification
# - Give the user 3 attempts to enter their ATM PIN.
# - If correct, allow access.
# - If incorrect, show remaining attempts.
# - After 3 incorrect attempts, block ATM access.

# def pin_verification():
#     attempts = 0
#     pin = "1234"
#     while attempts < 3:
#         enter_pin = input("Enter your pin : ")
#         if enter_pin == pin:
#             print("Logged in successfully !")
#             break
#         elif enter_pin != pin:
#             print("Enter wrong pin,Try again!")
#             attempts += 1
#             print("Remaining attempts :", 3 - attempts)
#     else :
#         print("Account has been locked due to wrong attepts!")
# pin_verification()

#Mini Statement
# global balance
# balance = 0
# def deposit():
#     deposit_amount = input("Enter deposit amount : ")
#     balance += deposit_amount
# def withdraw():
#     withdraw_amount = input("Enter withdraw amount : ")
#     balance -=withdraw_amount
    
# def transfer():
#     transfer_amount =input("Enter transfer amount : ")
#     balance -= transfer_amount

# transaction_history = {}
# def transaction():
#     pass
