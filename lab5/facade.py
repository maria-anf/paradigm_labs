from prototype import Box  # сздаем метод show() который вычисляет и выводит характеристики фигур одним вызовом


class FigureFacade:
    def show(self, figure):
        print("Площадь:", round(figure.area(), 2))

        if isinstance(figure, Box):
            print("Сумма длин рёбер:", figure.edge_sum())
        else:
            print("Периметр:", round(figure.perimeter(), 2))
