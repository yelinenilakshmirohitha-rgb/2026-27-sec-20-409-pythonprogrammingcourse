# Demonstrate constructor (__init__) in a class

class Student:
    # Constructor: runs automatically when an object is created
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)


# Creating objects calls the constructor automatically
student1 = Student("Ravi", 101)
student2 = Student("Anita", 102)

student1.display()
student2.display()