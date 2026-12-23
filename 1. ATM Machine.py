balance = 10000

while True:
    print("Welcome to ATM Machine")
    print("1. Check your Balance")
    print("2. Withdraw your Money")
    print("3. Deposit your Money")
    print("4. Exit")

    choose = input("Choose your 1-4 Digit :")


    if choose == "1":
        print("New balance",balance)

    elif choose == "2":
        withdraw_amount = int(input("How much money do you want to withdraw?"))                
        if withdraw_amount > balance:
            print("Insufficient balance! You do not have much Money")
        else:
            balance = balance - withdraw_amount
            print("New balance",balance)

    elif choose == "3":
        deposit_amount = int(input("How much money should i put in?"))
        balance = balance + deposit_amount
        print("New balance",balance)

    elif choose == "4":
        print("Allah Hafiz")
        break

    else:
        print("Please Enter your 1-4 digit! Try again")

