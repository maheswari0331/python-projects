Balance=10000
while True:
    print("\n 1.balance")
    print("2.deposite")
    print("3.withdraw")
    print("4.exit")
    choice=int(input("enter your choice:"))
    if choice==1:
        print("Balance:", Balance)
    elif choice==2:
        amount=int(input("enter the deposite amount:"))
        Balance += amount
        print("Amount deposited successfully")
    elif choice==3:
        amount=int(input("enter the withdraw amount:"))
        if amount <= Balance:
            Balance -= amount
            print("amount withdraw successfully")
        else:
            print("insufficient balance")
    elif choice==4:
        print("exit")
        break
    else:
        print("invalid choice")

