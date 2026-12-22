from prototype import Rhombus, Box, Ellipse  # польз-ль выб-т фигуру, прог-ма созд-т ее копию, изм размер копии, доб-т обе фигуры в список и выв-т рез-ты
from iterator import FigureList
from facade import FigureFacade

# Лабораторная работа №5 Анфиногеновой Марии

# Создаём список фигур и фасад
figures = FigureList()
facade = FigureFacade()

# Меню
print("1. Ромб")
print("2. Параллелепипед")
print("3. Эллипс")

choice = input("Выберите фигуру: ")

# Создаём фигуру
if choice == "1":
    figure = Rhombus(5, 4)
elif choice == "2":
    figure = Box(2, 3, 4)
elif choice == "3":
    figure = Ellipse(5, 3)
else:
    print("Неверный выбор")
    exit()

# Прототип — создаём копию фигуры
new_figure = figure.clone()
new_figure.a = 10

# Добавляем фигуры в список
figures.add(figure)
figures.add(new_figure)

# Итератор — перебираем фигуры
for item in figures:
    if item is figure:
        print("Оригинал:")
    else:
        print("Копия:")

    # Фасад — выводим результаты
    facade.show(item)
