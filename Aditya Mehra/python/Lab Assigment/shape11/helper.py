from .Circle import Circle
from .Rectangle import Rectangle

def test_shapes():
    c = Circle(3)
    r = Rectangle(4, 5)

    print("Circle Area:", c.area())
    print("Rectangle Area:", r.area())
