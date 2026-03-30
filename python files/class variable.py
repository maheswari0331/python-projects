class phone:
    charger_type="type c"
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def display(self):
        print("brand:",self.brand)
        print("price:",self.price)
        print("charger:",phone.charger_type)
mobile=phone("samsung",20000)
mobile.display()

