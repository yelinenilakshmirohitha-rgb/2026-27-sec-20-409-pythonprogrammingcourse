# Multiple inheritance

class Father:
    def drive(self):
        print("Father can drive")


class Mother:
    def cook(self):
        print("Mother can cook")


class Child(Father, Mother):
    def study(self):
        print("Child can study")


child1 = Child()

child1.drive()
child1.cook()
child1.study()


# Multilevel inheritance

class Grandfather:
    def farm(self):
        print("Grandfather can farm")


class Father2(Grandfather):
    def drive(self):
        print("Father can drive")


class Son(Father2):
    def play(self):
        print("Son can play")


son1 = Son()

son1.farm()
son1.drive()
son1.play()