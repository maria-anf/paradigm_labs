
from math import pi, sqrt
from lab_python_oop.figure import Figure


class Ellipse(Figure):
    def __init__(self, a, b):
        super().__init__()
        self.a = abs(a)
        self.b = abs(b)

    # Свойство для первой полуоси
    @property
    def a(self):
        return self.__a

    @a.setter
    def a(self, value):
        if value <= 0:
            raise ValueError("Полуось должна быть больше нуля")
        self.__a = value

    # Свойство для второй полуоси
    @property
    def b(self):
        return self.__b

    @b.setter
    def b(self, value):
        if value <= 0:
            raise ValueError("Полуось должна быть больше нуля")
        self.__b = value

    # Вычисление площади
    def area(self):
        return pi * self.__a * self.__b

    # Вычисление периметра
    def perimeter(self):
        return pi * (
            3 * (self.__a + self.__b)
            - sqrt((3 * self.__a + self.__b) *
                   (self.__a + 3 * self.__b))
        )

    def __str__(self):
        return "Эллипс"
