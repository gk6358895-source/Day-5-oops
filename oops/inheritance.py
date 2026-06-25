class vehicle():#parent class

    milage=20
    wheel=4

    def forword(self):
        print("Move forword")

class car(vehicle):#inhiratence child class
    airbags=2

car1=car()
print(car1.airbags)
print(car1.milage)
print(car1.wheel)    

car1.forword()