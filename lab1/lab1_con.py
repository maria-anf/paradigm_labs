import sys
import math


args = sys.argv[1:]

#  Ввод коэффициента A
a = None
if len(args) > 0:
    try:
        a = float(args[0])
    except ValueError:
        print(f"Значение '{args[0]}' из командной строки некорректно — "
              f"введите коэффициент с клавиатуры.")
while a is None:
    try:
        a = float(input("Введите A: "))
    except ValueError:
        print("Некорректный ввод. Ожидается действительное число. Повторите.")

#  Ввод коэффициента B
b = None
if len(args) > 1:
    try:
        b = float(args[1])
    except ValueError:
        print(f"Значение '{args[1]}' из командной строки некорректно — "
              f"введите коэффициент с клавиатуры.")
while b is None:
    try:
        b = float(input("Введите B: "))
    except ValueError:
        print("Некорректный ввод. Ожидается действительное число. Повторите.")

#  Ввод коэффициента C
c = None
if len(args) > 2:
    try:
        c = float(args[2])
    except ValueError:
        print(f"Значение '{args[2]}' из командной строки некорректно — "
              f"введите коэффициент с клавиатуры.")
while c is None:
    try:
        c = float(input("Введите C: "))
    except ValueError:
        print("Некорректный ввод. Ожидается действительное число. Повторите.")

#  Решение биквадратного уравнения
if a == 0:
    print("Коэффициент A не может быть равен 0 — уравнение не биквадратное.")
else:
    d = b * b - 4 * a * c
    roots = []

    if d < 0:
        roots = []
    elif d == 0:
        t = -b / (2 * a)
        if t < 0:
            roots = []
        elif t == 0:
            roots = [0.0]
        else:
            roots = [math.sqrt(t), -math.sqrt(t)]
    else:
        t1 = (-b + math.sqrt(d)) / (2 * a)
        t2 = (-b - math.sqrt(d)) / (2 * a)
        for t in (t1, t2):
            if t < 0:
                continue
            elif t == 0:
                roots.append(0.0)
            else:
                roots.append(math.sqrt(t))
                roots.append(-math.sqrt(t))

    #  Вывод результата
    if not roots:
        print("Действительных корней нет.")
    else:
        unique = sorted(set(roots))  # убираем дубли за счет множества и сортируем по возрастанию
        print("Действительные корни:")
        for r in unique:
            print(f"  x = {r:g}")
