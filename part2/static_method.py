"""
Static method - method defined inside a class which is neither bound to the object nor to the class
To create a static method, we use staticmethod decorator
"""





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

    @staticmethod
    def greet():
        print("welcome to staic part of python syllabuse")
           
            

student1 = Student("Ajeet", 1001)
student1.greet()



        
