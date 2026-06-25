class vehicle():#parent class

    milage=20
    wheel=4

    def forword(self):
        print("Move forword")

class car(vehicle):#inhiratence child class
    airbags=2

class bike(car):#inhiratence child class,call up on the car
    engine=1

car1=bike()
print(car1.airbags)
print(car1.milage)
print(car1.wheel) 
print(car1.engine) 
car1.forword()