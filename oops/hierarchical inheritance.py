class vehicle():#parent class

    milage=20
    wheel=4

    def forword(self):
        print("Move forword")

class car(vehicle):#inhiratence child class
    airbags=2

class bike(vehicle):#inhiratence child class
    engine=1

car1=car()
print(car1.airbags)
print(car1.milage)
print(car1.wheel)  

bike1=bike()
print(bike1.engine)
print(bike1.milage)
print(bike1.wheel)

bike1.forword()