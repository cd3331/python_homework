import math


# Task 5: Point class and Vector subclass
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def distance_to(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)


class Vector(Point):
    def __str__(self):
        return f"Vector<{self.x}, {self.y}>"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)


# Mainline: demonstrate
if __name__ == "__main__":
    p1 = Point(1, 2)
    p2 = Point(1, 2)
    p3 = Point(4, 6)

    print(p1)
    print(p1 == p2)  # True
    print(p1 == p3)  # False
    print(f"Distance from p1 to p3: {p1.distance_to(p3)}")

    v1 = Vector(1, 2)
    v2 = Vector(3, 4)
    v3 = v1 + v2

    print(v1)
    print(v2)
    print(v3)  # Vector<4, 6>
    print(f"Distance from v1 to v2: {v1.distance_to(v2)}")  # inherited from Point