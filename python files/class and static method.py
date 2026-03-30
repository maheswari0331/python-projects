# class method decorator
class student:
    schoolname="ABC school"
    @classmethod
    def changename(cls,newname):
        cls.schoolname=newname
print(student.schoolname)
student.changename("XYZ school")
print(student.schoolname)

# Example 2
class Person:
    species = "Human"  
    def __init__(self, name):
        self.name = name
    @classmethod
    def get_species(cls):
        return cls.species
print(Person.get_species()) 
p = Person("Alice")
print(p.get_species())

