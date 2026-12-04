import math
import time
menu = 0
while True:
    if menu == 0:
        print("ПР 4 Мухин Д.Е. Вариант 11")
        print("Задания для самостоятельного выполнения:")
        print("Выберите задание (1-3)")
        menu = int(input())
    elif menu == 1:
        chislo = int(input("Введите N: "))
        s = 0.0
        for k in range(1, chislo + 1):
            s = s + k / 6
        print("Сумма =", s)
    elif menu == 2:
        x = float(input("Введите x (|x| < 1): "))
        e = float(input("Введите точность e: "))
        left = math.pi ** 2 / 8 - math.pi / 4 * abs(x)
        s = 0.0
        n = 0
        term = math.cos(x)
        while abs(term) >= e:
            s = s + term
            n = n + 1
            k = 2 * n + 1
            term = math.cos(k * x) / (k * k)
        print("Левая часть =", left)
        print("Сумма ряда =", s)
        print("Число слагаемых =", n)
    elif menu == 3:
        a = float(input("Для начала введите A: "))
        b = float(input("Теперь введите B: "))
        c = float(input("И наконец введите C: "))
        cols = 0
        while a >= c:
            a = a - c
            cols = cols + 1
        rows = 0
        while b >= c:
            b = b - c
            rows = rows + 1
        total = 0
        for i in range(rows):
            total = total + cols
        print("Количество квадратов:", total)
    else:
        print("Такого номера задания нет!")
        print("Возвращаем вас назад...")
        time.sleep(2)
        menu = 0