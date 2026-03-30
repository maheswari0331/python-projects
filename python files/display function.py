class student:
    def __init__(self,name,roll,marks):
        self.name=name
        self.roll=roll
        self.marks=marks
    def display(self):
        print("name:",self.name)
        print("roll:",self.roll)
        print("marks:",self.marks)
s1=student("Rahul", 101, 85)
s1.display()

