balance = 3000

while True:
    print("\n--- ATM ---")
    print("1. Check Balance")
    print("2. Add Money")
    print("3. Take Money")
    print("4. Exit")

    option = input("Select option: ")

    if option == "1":
        print("Current Balance:", balance)

    elif option == "2":
        money = int(input("Enter amount to add: "))
        balance = balance + money
        print("Amount added")

    elif option == "3":
        money = int(input("Enter amount to take: "))
        if money <= balance:
            balance = balance - money
            print("Collect your cash")
        else:
            print("Not enough balance")

    elif option == "4":
        print("ATM closed")
        break

    else:
        print("Wrong option")