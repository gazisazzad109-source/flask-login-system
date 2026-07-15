class InsufficiantBalanceError(Exception):
    pass
class Bank:
    def __init__(self,balance):
        self.balance=balance
    def withdraw(self,amount):
        if amount>self.balance:
            raise InsufficiantBalanceError("not enough")
        self.balance-=amount
        print("Succesful")
    def pay(self):
        return self.balance
    
try:
    acc=Bank(int(input("Enter blance:")))
    acc.withdraw(int(input("Enter amount:")))
except InsufficiantBalanceError as e:
    print("Transiction Faile",e)

else:
    print(acc.pay())

finally:
    print("code running")





