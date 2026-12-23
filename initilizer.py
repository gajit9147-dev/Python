#__init__() method
#intance variable
class Student:

    def __init__(self, name,roll):  #this all part is instance variable creation method
        self.name=name
        self.roll=roll


student1= Student("Ajeet", 1001)
student2=Student("Rohan",1002)

print(student1.name,student1.roll)
print(student2.name,student2.roll)

print(student1.__dict__)
