from abc import ABC , abstractmethod
class Bank(ABC):
    @abstractmethod
    def transiction(self):
        pass

class Bkash(Bank):
    def transiction(self,amount):
        self.amount=amount
        print(f"Bkash: {self.amount} taka payment!")

class Nagad(Bank):
    def transiction(self,amount):
        self.amount=amount
        print(f"Nagad: {self.amount} taka payment!")
class SavingsAccount(Bank):
    def transiction(self, amount):
        self.amount=amount
        print(f"SavingsAccount: {self.amount} taka!")
    def interest(self):
        print("Interest 10%")

a=SavingsAccount()
b=Bkash()
c=Nagad()

b.transiction(int(input("enter:")))
c.transiction(int(input("enter:")))
a.transiction(int(input("enter:")))
a.interest()