class Student:
    def __init__(self, marks):
        self.__marks = marks   # Private variable

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):
        self.__marks = marks


# Create object
student1 = Student(75)

# Get marks
print("Marks:", student1.get_marks())

# Set new marks
student1.set_marks(90)

# Get updated marks
print("New Marks:", student1.get_marks())