import sys
import math


def get_coefficient(prompt, cli_value=None):
    """Запрашивает коэффициент. Сначала проверяет значение из командной строки,
    при некорректности — переходит к вводу с клавиатуры."""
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


def compute_discriminant(a, b, c):
    """Дискриминант квадратного уравнения относительно t = x²."""
    return b * b - 4 * a * c


def roots_from_t(t):
    """Возвращает действительные x по найденному t = x²."""
    if t < 0:
        return []
    if t == 0:
        return [0.0]
    return [math.sqrt(t), -math.sqrt(t)]


def solve_biquadratic(a, b, c):
    """Возвращает список действительных корней x.
    Если a = 0, уравнение не биквадратное — возвращает None."""
    if a == 0:
        return None

    d = compute_discriminant(a, b, c)

    if d < 0:
        return []

    if d == 0:
        t = -b / (2 * a)
        return roots_from_t(t)

    t1 = (-b + math.sqrt(d)) / (2 * a)
    t2 = (-b - math.sqrt(d)) / (2 * a)
    return roots_from_t(t1) + roots_from_t(t2)


def print_result(roots):
    """Выводит результат решения на экран."""
    if roots is None:
        print("Коэффициент A не может быть равен 0 — уравнение не биквадратное.")
        return
    if not roots:
        print("Действительных корней нет.")
        return
    unique = sorted(set(roots))  # убираем дубли и сортируем по возрастанию
    print("Действительные корни:")
    for r in unique:
        print(f"  x = {r:g}")


def main():
    args = sys.argv[1:]
    a_cl = args[0] if len(args) > 0 else None
    b_cl = args[1] if len(args) > 1 else None
    c_cl = args[2] if len(args) > 2 else None

    a = get_coefficient("Введите A: ", a_cl)
    b = get_coefficient("Введите B: ", b_cl)
    c = get_coefficient("Введите C: ", c_cl)

    roots = solve_biquadratic(a, b, c)
    print_result(roots)


if __name__ == "__main__":
    main()
