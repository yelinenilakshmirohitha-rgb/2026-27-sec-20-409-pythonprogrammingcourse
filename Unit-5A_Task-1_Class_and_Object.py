# Create a class
class Student:
    # Constructor to initialize attributes
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    # Create a method
    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)


# Create an object
student1 = Student("Ravi", 101)

# Access attributes
print(student1.name)
print(student1.roll_no)

# Call a method
student1.display()