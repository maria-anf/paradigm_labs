
from abc import ABC, abstractmethod


class Figure(ABC):
    # Абстрактный метод вычисления площади
    @abstractmethod  # Абстрактный - не имеет реализации
    def area(self):  # self - указатель на себя
        pass

    # Абстрактный метод вычисления периметра
    @abstractmethod
    def perimeter(self):
        pass

    # Обычный метод вывода информации
    def info(self):
        print("Это геометрическая фигура")
