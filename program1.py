import math

class cse:
    def mech(self, radius):
        return math.pi * radius ** 2


radius = float(input("Enter the radius: "))
circle = cse()
area = circle.mech(radius)

print("Area of the circle:", area)