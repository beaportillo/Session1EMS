class Point:
    def __init__(self, x, y):
        """Constructor for Point class.

        Initializes a new Point object with given x and y coordinates.

        Args:
            x (float): The x-coordinate of the point.
            y (float): The y-coordinate of the point.
        """
        self.x = x
        self.y = y

    def __str__(self):
        """
        Return a string representation of the Point object.
        :return: p<x,y>
        """
        return f"p<{self.x},{self.y}>"

    def __repr__(self):
        return self.__str__()

    def distance_origin(self):
        """
        Calculate the distance of the point from the origin (0,0).
        :return: distance from origin
        """
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def distance_other(self, other):
        """
        Calculate the distance between this point and another point.
        :param other: another Point object
        :return: distance between the two points
        """
        if not isinstance(other, Point):
            raise TypeError("distance_other expects a Point object")
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

    def __lt__(self, other):
        """
        Compare two Point objects by distance from the origin.
        :param other: another Point object
        :return: bool
        """
        if not isinstance(other, Point):
            return NotImplemented
        return self.distance_origin() < other.distance_origin()
    def __eq__(self, other):
        if not isinstance(other, (int, float)):
            return self.distance_origin() == other
        return self.distance_origin() == other.distance_origin()
    def __mul__(self, other):
        if isinstance(other, int):
            return Point(self.x * other, self.y * other)
        raise TypeError("Can only multiply by an integer!")
    def __gt__(self, other):
        if isinstance(other, (int, float)):
            return self.distance_origin() > other
        return self.distance_origin() > other.distance_origin()



p1 = Point(1, 2)
p2 = Point(3, 4)
print(p1.x, p1.y)
print(p1)

p3 = Point(4, 3)
print(p3.distance_origin())

p4 = Point(12, 5)
print(p4.distance_origin())

points = [p1, p2, p3, p4, Point(-2, 6)]
points.append(Point(5, -5))

# x coordinate of the 5th point in the list
print(points[4].x)
print(points[5].distance_origin())

print(points)
points.sort()
print(points)

print(Point(7, 11).distance_other(Point(7, 15)))

print()