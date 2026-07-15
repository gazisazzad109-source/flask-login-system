class ShoppingCart:
    def __init__(self):
        self.item=[]
    def add (self):
        name=input("Enter the name:")
        price=int(input("Enter the price:"))
        self.item.append({"name": name, "price": price})

    def remove (self):
        name=input("Enter to remove:")
        for i in self.item:
           if i['name'] ==name:
                self.item.remove(i)
                print(f'{name} removed')
                break
        else:
            print("nai kahli")

    def total(self):
        total=0
        for i in self.item:
            total+=i["price"]
        print(f"Total: {total}")

app=ShoppingCart()
app.add() 
app.remove()
app.total()