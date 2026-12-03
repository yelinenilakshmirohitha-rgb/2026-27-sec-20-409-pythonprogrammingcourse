class Student:
    school = "ABC College"   # Class variable

    def __init__(self, name, marks):
        self.name = name     # Instance variables
        self.marks = marks

    # Instance method
    def show_details(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    # Class method
    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school

    # Static method
    @staticmethod
    def is_pass(marks):
        return marks >= 40


# Create an object
student1 = Student("Ravi", 75)

# Instance method
student1.show_details()

# Class method
Student.change_school("XYZ College")
print("School:", Student.school)

# Static method
print("Pass:", Student.is_pass(student1.marks))