class Shape:
    def area(self):
        print("Round")

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        super().area()
        return 3.14*self.radius*self.radius
    
class Rectangle(Shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width

a=Circle(5)
b=Rectangle(7,9)

print(a.area())
print(b.area())