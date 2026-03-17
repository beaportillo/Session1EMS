from point_class import Point

class ColorPoint(Point):
    def __init__(self, x, y, color):
        super().__init__(x, y)
        self.color = color

p1 = ColorPoint(0, 0, "red")
p2 = ColorPoint(10, 10, "green")
print(p1.x, p1.y, p1.color)