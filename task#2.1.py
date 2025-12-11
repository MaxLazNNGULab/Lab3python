import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.color = "нет цвета"

    def print(self):
        print(f"Точка: x={self.x}, y={self.y}, цвет={self.color}")

    def SetColor(self, color):
        self.color = color


class Circle(Point):
    def __init__(self, x, y, radius):
        super().__init__(x, y)
        self.radius = radius
        self.color_c = "нет цвета"

    def print(self):
        print(f"Круг: x={self.x}, y={self.y}, радиус={self.radius}, цвет={self.color_c}")

    def SetColorС(self, color):
        self.color_c = color

    def CircleS(self):
        return math.pi * self.radius ** 2

    def SetRadius(self, radius):
        self.radius = radius


class Sphere(Circle):
    def __init__(self, x, y, r_small, r_big):
        super().__init__(x, y, r_small)
        self.r_small = r_small
        self.r_big = r_big
        self.color_s = "нет цвета"

    def print(self):
        print(f"Сфера: x={self.x}, y={self.y}, "
              f"малый радиус={self.r_small}, большой радиус={self.r_big}, "
              f"цвет={self.color_s}")

    def SetColorС(self, color):
        self.color_s = color

    def CircleS(self):
        return 4 * math.pi * self.r_big ** 2

    def SetRadius(self, r_small, r_big):
        self.r_small = r_small
        self.r_big = r_big
