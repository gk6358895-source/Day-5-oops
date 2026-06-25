class car():
    wheels=4
    airbags=2
    milage=15

    def moveforword(self):
        print("car is moving")

    def movebackword(self):
        print("car is moving backword")

car1=car()
print(car1.wheels)
print(car1.airbags)

car2=car()
print(car2.wheels)
car2.airbags=3
print(car2.airbags)
car1.moveforword()
