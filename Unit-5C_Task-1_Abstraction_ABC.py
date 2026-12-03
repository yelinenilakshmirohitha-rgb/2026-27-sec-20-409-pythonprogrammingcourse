from abc import ABC, abstractmethod


# Abstract class
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


# Child class
class Dog(Animal):

    def sound(self):
        print("Dog barks")


# Create object of child class
dog1 = Dog()

# Call method
dog1.sound()