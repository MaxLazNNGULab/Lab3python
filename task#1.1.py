class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def print(self):
        print(f"Ширина: {self.width}, Высота: {self.height}")

    def PrintP(self):
        return 2 * (self.width + self.height)

    def PrintS(self):
        return self.width * self.height

    def change_height(self, new_height):
        if isinstance(new_height, (int, float)) and new_height > 0:
            self.height = new_height
        else:
            print("Ошибка: значение должно быть положительным числом!")

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return False
        if self.PrintS() == other.PrintS():
            print("Площади прямоугольников равны")
        else:
            print("Площади прямоугольников НЕ равны")
        return self.PrintS() == other.PrintS()
