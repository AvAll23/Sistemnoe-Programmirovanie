print("ПР 5 Мухин Д.Е. Вариант 11")

def count(a, minimum, maximum):
    k = 0
    for x in a:
        if x >= minimum and x < maximum:
            k += 1
    return k
a = [1, 2, 3, 4, 5]
b = [1.5, 2.5, 3.5, 4.5, 5.5]
c = [-5, -2, 0, 2, 5]
print(count(a, 2, 5))
print(count(b, 1.5, 4.5))
print(count(c, -5, 1))