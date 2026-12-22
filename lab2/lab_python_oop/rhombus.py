
from lab_python_oop.figure import Figure


class Rhombus(Figure):
    def __init__(self, side, height):  # конструктор
        super().__init__()  # вызываем конструктор родителя
        self.__side = abs(side)
        self.__height = abs(height)

    # Свойство для стороны
    @property  # геттер, возвращает длину стороны side
    def side(self):
        return self.__side

    @side.setter
    def side(self, value):
        if value <= 0:
            raise ValueError("Сторона должна быть больше нуля")
        self.__side = value

    # Свойство для высоты
    @property
    def height(self):
        return self.__height

    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError("Высота должна быть больше нуля")
        self.__height = value

    # Вычисление площади
    def area(self):
        return self.__side * self.__height

    # Вычисление периметра
    def perimeter(self):
        return 4 * self.__side

    # Вывод информации
    def info(self):
        print("Фигура: ромб")
        print("Сторона:", self.__side)
        print("Высота:", self.__height)
        print("Площадь:", self.area())
        print("Периметр:", self.perimeter())

    # Строковое представление объекта
    def __str__(self):
        return "Ромб"
