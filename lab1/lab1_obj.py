import sys
import math


class CoefficientReader:
    """Читает коэффициенты: из командной строки или с клавиатуры."""

    def read(self, prompt, cli_value=None):
        if cli_value is not None:
            try:
                return float(cli_value)
            except ValueError:
                print(f"Значение '{cli_value}' из командной строки некорректно — "
                      f"введите коэффициент с клавиатуры.")
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Некорректный ввод. Ожидается действительное число. Повторите.")


class BiquadraticEquation:
    """Биквадратное уравнение ax^4 + bx^2 + c = 0."""

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def discriminant(self):
        """Дискриминант квадратного уравнения относительно x^2."""
        return self.b ** 2 - 4 * self.a * self.c

    def roots_from_t(self, t):
        """Корни x, соответствующие значению t = x^2."""
        if t < 0:
            return []
        if t == 0:
            return [0.0]
        return [math.sqrt(t), -math.sqrt(t)]

    def solve(self):
        """Возвращает список действительных корней x.
        Если a = 0, уравнение не биквадратное — возвращает None."""
        if self.a == 0:
            return None

        d = self.discriminant()

        if d < 0:
            return []

        if d == 0:
            t = -self.b / (2 * self.a)
            return self.roots_from_t(t)

        t1 = (-self.b + math.sqrt(d)) / (2 * self.a)
        t2 = (-self.b - math.sqrt(d)) / (2 * self.a)
        return self.roots_from_t(t1) + self.roots_from_t(t2)


class BiquadraticConsoleApp:
    """Консольное приложение: связывает ввод и решение."""

    def __init__(self):
        self.args = sys.argv[1:]

    def command_line_arg(self, index):
        """Возвращает аргумент командной строки по индексу или None."""
        if len(self.args) > index:
            return self.args[index]
        return None

    def run(self):
        reader = CoefficientReader()

        a = reader.read("Введите A: ", self.command_line_arg(0))
        b = reader.read("Введите B: ", self.command_line_arg(1))
        c = reader.read("Введите C: ", self.command_line_arg(2))

        equation = BiquadraticEquation(a, b, c)
        roots = equation.solve()

        if roots is None:
            print("Коэффициент A не может быть равен 0 — уравнение не биквадратное.")
            return

        if not roots:
            print("Действительных корней нет.")
            return

        print("Действительные корни:")
        for r in sorted(set(roots)):
            print(f"  x = {r:g}")


if __name__ == "__main__":
    BiquadraticConsoleApp().run()
