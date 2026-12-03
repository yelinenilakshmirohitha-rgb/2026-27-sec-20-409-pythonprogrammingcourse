class Student:
    def __init__(self, name, marks, attendance):
        self.name = name              # Public attribute
        self._attendance = attendance # Protected attribute
        self.__marks = marks          # Private attribute

    def show_marks(self):
        return self.__marks

    def change_marks(self, new_marks):
        self.__marks = new_marks


# Create an object
student1 = Student("Ravi", 75, 90)

# Test case 1: Public attribute
assert student1.name == "Ravi"

# Test case 2: Protected attribute
assert student1._attendance == 90

# Test case 3: Private attribute accessed through a method
assert student1.show_marks() == 75

# Test case 4: Change private attribute through a method
student1.change_marks(85)
assert student1.show_marks() == 85

# Test case 5: Check name again
assert student1.name == "Ravi"

print("All 5 test cases passed.")