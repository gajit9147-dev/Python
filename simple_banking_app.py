def check_balance():
    print(f"Your current Balance is {balance}")

def Deposite(amount):
    global balance

    if amount > 0:
     balance +=amount

    else:
        print("Can not add negative number *")

def withdraw(amount):
    global balance
    if balance<=0:
     print("Can not withdraw negative or Zero balance")

    elif amount>balance:
     print("Can not withdraw . Insuffiencent Blance")

    else: 
         
     balance -=amount
 
balance=10000

print("Welcome to Ajeet Banking!!!")



while True:
    print("1. Check your Balance" )
    print("2. Deposit an Amount")
    print("3. Withdraw an Amount")
    print("4. Quit")

    choice= int(input("Enter our choice (1-4):"))

    if choice == 1 :
        check_balance()
    elif choice ==2 :
        amt=float(input("Enter Your Amount:"))
        Deposite(amt)
    elif choice ==3:
        amt=float(input("Enter the amount to wothdraw:"))
        withdraw(amt)

    elif choice==4:
        break
    else:
        print("Invalid Choice !!! Re-try again ")    

print("Thank you for Choice my Banking service")            




