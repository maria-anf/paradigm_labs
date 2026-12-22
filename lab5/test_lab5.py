import unittest
from prototype import Rhombus, Box, Ellipse
from iterator import FigureList


class TestFigures(unittest.TestCase):

    # Проверка площади ромба
    def test_area(self):
        figure = Rhombus(5, 4)
        self.assertEqual(figure.area(), 20)

    # Проверка периметра ромба
    def test_perimeter(self):
        figure = Rhombus(5, 4)
        self.assertEqual(figure.perimeter(), 20)

    # Проверка площади параллелепипеда
    def test_box(self):
        figure = Box(2, 3, 4)
        self.assertEqual(figure.area(), 52)

    # Проверка площади эллипса
    def test_ellipse(self):
        figure = Ellipse(5, 3)
        self.assertEqual(round(figure.area(), 2), 47.12)

    # Проверка прототипа
    def test_clone(self):
        figure = Rhombus(5, 4)
        new_figure = figure.clone()
        new_figure.a = 10
        self.assertEqual(figure.a, 5)
        self.assertEqual(new_figure.a, 10)

    # Проверка итератора
    def test_iterator(self):
        figures = FigureList()
        figure = Rhombus(5, 4)
        figures.add(figure)
        self.assertEqual(list(figures), [figure])


if __name__ == "__main__":
    unittest.main()
