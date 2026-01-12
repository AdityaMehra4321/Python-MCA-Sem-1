import math
from shap.point import point

class circle:
    def __init__(self, center, radius):
        self.center = center
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def circumference(self):
        return 2 * math.pi * self.radius

    def display(self):
        return f"Center: {self.center.display()}, Radius: {self.radius}"
