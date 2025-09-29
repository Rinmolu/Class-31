from abc import ABC
class Animal(ABC):
    def move(self):
        pass
class Human(Animal):
    def move(self):
        print("I can walk and run.")
class Snake(Animal):
    def move(self):
        print("I can crawl.")
class Dog(Animal):
    def move(self):
        print("I can bark.")
human = Human()
human.move()
s1 = Snake()
d1 = Dog()
d1.move()
s1.move()