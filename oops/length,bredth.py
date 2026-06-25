class Rectangle:

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        area = self.length * self.breadth
        print("Area of Rectangle:", area)


# Create object
r1 = Rectangle(10, 5)

# Call the method
r1.area()