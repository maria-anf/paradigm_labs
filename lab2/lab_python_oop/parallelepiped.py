
from lab_python_oop.figure import Figure


class Parallelepiped(Figure):
    def __init__(self, length, width, height):
        super().__init__()
        self.length = abs(length)
        self.width = abs(width)
        self.height = abs(height)

    # Свойство для длины
    @property
    def length(self):
        return self.__length

    @length.setter
    def length(self, value):
        if value <= 0:
            raise ValueError("Длина должна быть больше нуля")
        self.__length = value

    # Свойство для ширины
    @property
    def width(self):
        return self.__width

    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError("Ширина должна быть больше нуля")
        self.__width = value

    # Свойство для высоты
    @property
    def height(self):
        return self.__height

    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError("Высота должна быть больше нуля")
        self.__height = value

    # Вычисление площади поверхности
    def area(self):
        return 2 * (
            self.__length * self.__width
            + self.__width * self.__height
            + self.__length * self.__height
        )

    # Суммарная длина всех рёбер
    def perimeter(self):
        return 4 * (self.__length + self.__width + self.__height)

    def __str__(self):
        return "Параллелепипед"
