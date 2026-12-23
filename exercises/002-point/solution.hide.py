class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


print(Point(1, 2))
print([Point(0, 0), Point(-3, 5)])
