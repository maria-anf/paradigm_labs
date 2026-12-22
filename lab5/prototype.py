import copy
import math


# Родительский класс
class Figure:
    def clone(self):
        return copy.copy(self)


# Ромб
class Rhombus(Figure):
    def __init__(self, a, h):
        self.a = a
        self.h = h

    def area(self):
        return self.a * self.h

    def perimeter(self):
        return 4 * self.a


# Прямоугольный параллелепипед
class Box(Figure):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        return 2 * (self.a * self.b + self.a * self.c + self.b * self.c)

    def edge_sum(self):
        return 4 * (self.a + self.b + self.c)


# Эллипс
class Ellipse(Figure):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def area(self):
        return math.pi * self.a * self.b

    def perimeter(self):
        a = self.a
        b = self.b
        return math.pi * (3 * (a + b) - math.sqrt((3 * a + b) * (a + 3 * b)))
