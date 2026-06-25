from abc import ABC, abstractmethod

class car(ABC):#abstract class

    @abstractmethod
    def forword(self):
        pass
    @abstractmethod
    def backword(self):
        pass
    @abstractmethod
    def left(self):
        pass

class shift(car):#child class

    def forword(self):
        print("car is moving forword")

    def backword(self):
        print("car is moving backword")        

    def left(self):
        print("car is turning left")        


class toyota(shift):#child class

    def forword(self):
        print("toyota is moving forword")

    def backword(self):
        print("toyota is moving backword")        

    def left(self):
        print("toyota is turning left")



toyota1=toyota()
toyota1.forword()        


'''
abstraction is an they assign the value to the variable and they can be used in the child class.
 abstract class is a class that contains one or more abstract methods.
 an abstract method is a method that is declared, but contains no implementation. abstract classes 
 cannot be instantiated, but they can be subclassed.
'''