#check numeric values 
while True:

    options = input("Please choose an option based on what you need to do: ")

    if options.isnumeric():
        print("Valid numeric input")
        break
    else:
        print("Please enter numbers only")
        continue