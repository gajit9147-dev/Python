
"""
Class variables are defined at the class level.
Same copy of the class variables are shared among the objects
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

student1 = Student("Ajeet", 1001)
print(student1.college_name)
print(student1.departments)