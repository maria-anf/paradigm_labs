
from colorama import init, Fore, Style  # внешняя библиотека для вывода цветом в консоль, пример для пипа

from lab_python_oop.rhombus import Rhombus
from lab_python_oop.parallelepiped import Parallelepiped
from lab_python_oop.ellipse import Ellipse

                
# Включаем поддержку цветов
init(autoreset=True)


def main():
    print(Fore.CYAN + "ГЕОМЕТРИЧЕСКИЕ ФИГУРЫ")
    print("Выберите фигуру:")
    print("1 - Ромб")
    print("2 - Параллелепипед")
    print("3 - Эллипс")

    choice = input("Ваш выбор: ")

    try:
        if choice == "1":
            side = float(input("Введите сторону ромба: "))
            height = float(input("Введите высоту ромба: "))
            figure = Rhombus(side, height)

        elif choice == "2":
            length = float(input("Введите длину: "))
            width = float(input("Введите ширину: "))
            height = float(input("Введите высоту: "))
            figure = Parallelepiped(length, width, height)

        elif choice == "3":
            a = float(input("Введите первую полуось: "))
            b = float(input("Введите вторую полуось: "))
            figure = Ellipse(a, b)

        else:
            print(Fore.RED + "Неверный выбор!")
            return

        print(Style.BRIGHT + Fore.GREEN + "\nРезультат:")
        print("Название:", figure)
        print("Площадь:", round(figure.area(), 2))
        print("Периметр:", round(figure.perimeter(), 2))

        print("\nДополнительная информация:")
        figure.info()

    except ValueError as error:
        print(Fore.RED + "Ошибка:", error)


if __name__ == "__main__":
    main()
