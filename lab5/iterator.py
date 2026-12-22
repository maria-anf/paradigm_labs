class FigureList:  # создаем список фигур, в который можно добавлять объекты и пирибирать их по очереди с помощью цикла for
    def __init__(self):
        self.figures = []

    # Добавление фигуры
    def add(self, figure):
        self.figures.append(figure)

    # Перебор фигур
    def __iter__(self):
        return iter(self.figures)
