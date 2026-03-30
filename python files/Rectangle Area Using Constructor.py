class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        print("Area:",self.length*self.width)
R1=Rectangle(100,50)
R1.area()