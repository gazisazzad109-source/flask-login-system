class Bank:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance

    def get_balance(self):
        return self.__balance
    def get_name(self):
        return self.name
    def set_balance(self,new_balance):
        if new_balance<0:
            print("Negative balance allowed na!")
        else:
            self.__balance=new_balance

a1=Bank("GGS",5000)

print(a1.get_name())

a1.set_balance(500)
print(a1.get_balance())

a1.set_balance(-100)