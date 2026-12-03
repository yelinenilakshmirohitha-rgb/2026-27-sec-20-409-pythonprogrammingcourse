# Parent class
class Animal:
    def sound(self):
        print("Animal makes a sound")


# Child class
class Dog(Animal):
    # Overriding the parent class method
    def sound(self):
        print("Dog barks")


# Create object of child class
dog1 = Dog()

# Call overridden method
dog1.sound()