"""Практическая работа 7. Одномерные массивы."""

def vvod_spiska(n, veshestv=False):
    tip = float if veshestv else int
    a = []
    for i in range(n):
        print('Введите', i, 'элемент:')
        a.append(tip(input()))
    return a



def var0():
    n = int(input('Введите длину массива: '))
    a = vvod_spiska(n)
    print('Исходный массив:', a)
    for i in range(n):
        if a[i] < 0:
            a[i] = -a[i]
    print('Полученный массив:', a)


def var1():
    n = int(input('Введите длину массива: '))
    a = vvod_spiska(n, True)
    print('Исходный массив:', a)
    sredn = sum(a) / n
    for i in range(n):
        if a[i] == 0:
            a[i] = sredn
    print('Среднее арифметическое:', sredn)
    print('Полученный массив:', a)


def var2():
    n = int(input('Введите длину массива: '))
    a = vvod_spiska(n)
    b = []
    c = []
    for x in a:
        if x > 0:
            b.append(x)
        else:
            c.append(x)
    print('Исходный массив:', a)
    print('Второй массив (положительные):', b)
    print('Третий массив (остальные):', c)


def var3():
    a = vvod_spiska(8)
    for i in range(8):
        if a[i] < 15:
            a[i] = a[i] * 2
    print('Преобразованный массив:', a)


def var4():
    n = int(input('Введите длину массива: '))
    a = vvod_spiska(n)
    b = []
    for x in a:
        if x % 2 != 0:
            b.append(x)
    if len(b) == 0:
        print('Нечётных чисел нет')
    else:
        b.sort(reverse=True)
        print('Нечётные по убыванию:', b)


def var5():
    a = vvod_spiska(10)
    b = []
    for x in a:
        if x not in b:
            b.append(x)
    print('Исходный массив:', a)
    print('Без повторов:', b)


def var6():
    a = vvod_spiska(10)
    summa = 0
    for x in a:
        if x > 5:
            summa += x
    print('Массив:', a)
    print('Сумма чисел > 5:', summa)


def var7():
    n = int(input('Введите длину массива: '))
    a = vvod_spiska(n)
    print('Исходный массив:', a)
    imin = a.index(min(a))
    imax = a.index(max(a))
    a[imin], a[imax] = a[imax], a[imin]
    print('Полученный массив:', a)

def var9():
    print('Массив A:')
    A = vvod_spiska(10)
    print('Массив B:')
    B = vvod_spiska(10)
    print('Исходный A:', A)
    print('Исходный B:', B)
    tmp = A[:]
    A[:] = B
    B[:] = tmp
    print('Новый A:', A)
    print('Новый B:', B)

def var10():
    a = vvod_spiska(15)
    staryi = a[:]
    for i in range(15):
        if a[i] < 10:
            a[i] = 0
        elif a[i] > 20:
            a[i] = 1
    print('Было:', *staryi)
    print('Стало:', *a)

def var11():
    n = int(input('Введите длину массива: '))
    a = vvod_spiska(n)
    b = []
    for x in a:
        if x % 2 == 0 and x < 10:
            b.append(x)
    if len(b) == 0:
        print('Таких чисел нет')
    else:
        b.sort()
        print('Результат:', b)

def var14():
    a = vvod_spiska(10)
    sredn = sum(a) / 10
    for i in range(10):
        if a[i] > sredn:
            a[i] = 1
    print('Среднее арифметическое:', sredn)
    print('Массив:', a)


if __name__ == "__main__":
    import argparse

    variants = {0: var0, 1: var1, 2: var2, 3: var3, 4: var4, 5: var5, 6: var6, 7: var7, 9: var9, 10: var10, 11: var11, 14: var14}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", type=int, choices=variants)
    variants[parser.parse_args().variant]()

