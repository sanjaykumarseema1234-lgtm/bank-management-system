from customer import Customer
from account import Account

c1 = Customer("sanjay",18,7569154797)
c2 = Customer("ram",18,7981425241)

a1 = Account(75691547,10000)
a2 = Account(79814252,9000)

while True:
    print("\n===== BANK MENU =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Transfer")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
       
       amount = int(input("Enter amount:"))
       account_number = int(input("enter account number"))

       if account_number == 75691547:
           a1.deposite(amount)
           print("deposit successful!")

       elif account_number == 79814252:
          a2.deposite(amount)
          print("deposit successful!")

       else:
           print("Account not found!")
           
    elif choice == "'2":
    		
    		amount = int(input("plase enter amount here :"))
    		account_number = int(input("enter account number :"))
    		
    		if account_number == 75691547:
    			a1.withdraw(amount)
    		elif account_number == 79814252:
    			a2.withdraw(amount)
    		else:
    			print("account not found !\n")
    			print("please try again !")
    		
    elif choice == "3":
        amount = int(input("Enter amount: "))
        another_account = int(input(" enter account number :"))
        
        if another_account == "75691547":
        	a1.deposite(another_account,amount)
        elif another_account == "7981252":
        	a2.deposite(another_account,amount)
        else:
        	print("acocunt number not found\n")
        	print("please tryb agian")

    elif choice == "4":
        account_number = int(input("enter your account number :"))
        
        if account_number == "75691547":
            a1.check_balance()
        
        elif account_number == "79814252":
            a2.check_balance()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")
        
  

    	
   
   