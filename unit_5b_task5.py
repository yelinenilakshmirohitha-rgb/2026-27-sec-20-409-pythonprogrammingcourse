class Number:
    def __init__(self, value):
        self.value = value

    # Overloading the + operator
    def __add__(self, other):
        return self.value + other.value


num1 = Number(10)
num2 = Number(20)

# Using + operator with objects
result = num1 + num2

print("Sum =", result)