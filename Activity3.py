from abc import ABC
class abcclass(ABC):
    def print(self,x):
        print("Passed value is ",x)
    def task(self):
        print("We are inside abstract class")
class testclass(abcclass):
    def task(self):
        print("I am inside test class.")
testobject = abcclass()
testobject.task()
testobject.print(10)

    
