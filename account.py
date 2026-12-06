from abc import ABC, abstractmethod


class Account(ABC):

    def __init__(self, account_number,balance):
        self.account_number = account_number
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposite(self, account_account,amount):
        if amount < 0:	
       	 print("invalid process\n")
       	 print("please try agian !")
        else:
            self.__balance += amount
            print(f"${amount} deposited successfully.")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient Balance")
        else:
            self.__balance -= amount
            print(f"${amount} withdrawn successfully")
            
    def transfer(self,another_account,amount):
            if amount < 0:
            	print("invalid process !")
            elif amount > self.__balance:
            	print("insufficient balance !")
            else:
            	self.__balance -= amount
            	print("transfer successfully completed !")
            	another_account.deposite(amount)
    
           	
            
     