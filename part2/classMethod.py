#cLass methods are methods defined inside the class that are bound to the class
# To craete a class method, we use to decorate ->classmethod

class Welcome:

    @classmethod

    def greet(cls):
        print(cls)

        print("Hey Ajeet You are learning python program")

wel=Welcome()
wel.greet()

class Student:

    # This is a class Student to manage student info and activities

    college_name = "ABC college"
    departments = ["Arts", "Commerce", "Science"]  # noqa: RUF012

    def __init__(self, name, roll):
        print(f"Calling the initializer for {self}!")
        self.name = name
        self.roll = roll

    def study(self, n_hours):
        print(f"The student studies for {n_hours} hours a day!")

    def sports(self, sports_name):
        print(f"The student plays {sports_name}")
    @classmethod
    def get_department(cls):
        print(f"The department course are: {cls.college_name}")

        for Department in cls.departments:
            print(Department)
            

student1 = Student("Ajeet", 1001)
print(student1.college_name)
print(student1.departments)
student1.get_department()
        
