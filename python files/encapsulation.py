# # # private method in encapsulation
class student:
    def __init__(self,age):
        self._age=age
    def get_age(self):
        return self._age
    def set_age(self,value):
        if value>18:
            print("eligible for vote")
        else:
            print("not eligible")
s1=student(20)
print(s1.get_age())
s1.set_age(15)
# # public method in encapsulation
# class college:
#     def __init__(self):
#         self.subject="computer"
      
# c1=college()
# print(c1.subject)
# c1.subject="economy"
# print(c1.subject)
# #private methos in encapsulation
# class college:
#     def __init__(self,subject):
#         self._subject=subject
      
# c1=college("computer")
# print(c1._subject)
# c1._subject="economy"
# print(c1._subject)
#@property method
# class student:
#     def __init__(self,age):
#         self._age=age
#     @property
#     def age(self):
#         return self._age
#     @age.setter
#     def age(self,value):
#         self._age=value
# s1=student(20)
# print(s1.age)

