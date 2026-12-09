"""Практическая работа 8. Функции и массивы."""

import math

def vvod_spiska(n):
    a = []
    for i in range(n):
        print('Введите', i, 'элемент:')
        a.append(int(input()))
    return a

def vvod_tochki(imya, razmer):
    koord = []
    for k in range(razmer):
        koord.append(float(input('Координата ' + str(k + 1) + ' точки ' + imya + ': ')))
    return koord

def rasstoyanie(p, q):
    s = 0
    for i in range(len(p)):
        s += (p[i] - q[i]) ** 2
    return math.sqrt(s)

def zamena(x):
    tmp = x[0]
    x[0] = x[len(x) - 1]
    x[len(x) - 1] = tmp

def var0():
    m = int(input('Введите длину массива: '))
    A = vvod_spiska(m)
    print('Исходный:', A)
    zamena(A)
    print('Полученный:', A)

def summa_srednee(a):
    s = sum(a)
    return s, s / len(a)

def var1():
    for k in range(3):
        n = int(input('Размер массива (до 15): '))
        a = vvod_spiska(n)
        s, sr = summa_srednee(a)
        print('Сумма:', s, 'Среднее арифметическое:', sr)

def ploshad_pryam(a, b):
    return a * b

def var2():
    for i in range(3):
        a = float(input('Сторона a: '))
        b = float(input('Сторона b: '))
        print('Площадь:', ploshad_pryam(a, b))

def sort_slovo(slovo):
    return ''.join(sorted(slovo))

def var3():
    stroka = input('Введите строку: ')
    slova = stroka.split()
    for i in range(len(slova)):
        slova[i] = sort_slovo(slova[i])
    print(' '.join(slova))

def vnutri(x, y, a, b, R):
    return (x - a) ** 2 + (y - b) ** 2 < R ** 2

def var4():
    a = float(input('a: '))
    b = float(input('b: '))
    R = float(input('R: '))
    kol = 0
    for imya in 'PFL':
        x = float(input('x точки ' + imya + ': '))
        y = float(input('y точки ' + imya + ': '))
        if vnutri(x, y, a, b, R):
            kol += 1
    print('Внутри окружности точек:', kol)

def var5():
    n = int(input('Введите число: '))
    deliteli = []
    for d in range(1, n + 1):
        if n % d == 0:
            deliteli.append(str(d))
    print(' '.join(deliteli))

def gerona(a, b, c):
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))


def var6():
    a = float(input('Сторона a: '))
    b = float(input('Сторона b: '))
    c = float(input('Сторона c: '))
    d = float(input('Сторона d: '))
    e = float(input('Диагональ (между сторонами a,b и c,d): '))
    print('Площадь:', gerona(a, b, e) + gerona(c, d, e))

def var7():
    n = int(input('Введите неотрицательное целое число: '))
    print(format(n, '010o'))

def proizv_srednee(a):
    p = 1
    for x in a:
        p *= x
    return p, sum(a) / len(a)


def var9():
    for k in range(3):
        n = int(input('Размер массива: '))
        a = vvod_spiska(n)
        p, sr = proizv_srednee(a)
        print('Произведение:', p, 'Среднее арифметическое:', sr)

def var10():
    stroka = input('Введите строку: ')
    slova = stroka.split()
    slova.reverse()
    print(' '.join(slova))

def nayti_max(M):
    mi, mj = 0, 0
    for i in range(len(M)):
        for j in range(len(M[i])):
            if M[i][j] > M[mi][mj]:
                mi, mj = i, j
    return mi, mj

def vvod_matricy():
    n = int(input('Строк: '))
    m = int(input('Столбцов: '))
    A = []
    for i in range(n):
        stroka = []
        for j in range(m):
            print('Введите [', i, ',', j, '] элемент')
            stroka.append(int(input()))
        A.append(stroka)
    return A

def var11():
    print('Матрица A')
    A = vvod_matricy()
    print('Матрица B')
    B = vvod_matricy()
    i1, j1 = nayti_max(A)
    i2, j2 = nayti_max(B)
    A[i1][j1], B[i2][j2] = B[i2][j2], A[i1][j1]
    print('A:')
    for s in A:
        print(*s)
    print('B:')
    for s in B:
        print(*s)

def mediana(a, b, c):  
    return 0.5 * math.sqrt(2 * b * b + 2 * c * c - a * a)


def var12():
    a = float(input('a: '))
    b = float(input('b: '))
    c = float(input('c: '))
    ma = mediana(a, b, c)
    mb = mediana(b, a, c)
    mc = mediana(c, a, b)
    print('Медианы исходного треугольника:', ma, mb, mc)
    print('Медианы треугольника из медиан:',
          mediana(ma, mb, mc), mediana(mb, ma, mc), mediana(mc, ma, mb))

def ugol(p):
    return math.atan2(p[1], p[0])


def var13():
    tochki = []
    for imya in 'XYZ':
        tochki.append(vvod_tochki(imya, 2))
    luchshaya = tochki[0]
    for t in tochki:
        if ugol(t) < ugol(luchshaya):
            luchshaya = t
    print('Точка с минимальным углом:', luchshaya)

def var14():
    tochki = []
    for imya in 'XYZP':
        tochki.append(vvod_tochki(imya, 2))
    maks = -1
    para = None
    for i in range(4):
        for j in range(i + 1, 4):
            d = rasstoyanie(tochki[i], tochki[j])
            if d > maks:
                maks = d
                para = (tochki[i], tochki[j])
    print('Максимальное расстояние:', maks, 'между', para)

def var15():
    tochki = []
    for imya in 'XYZT':
        tochki.append(vvod_tochki(imya, 3))
    mini = None
    para = None
    for i in range(4):
        for j in range(i + 1, 4):
            d = rasstoyanie(tochki[i], tochki[j])
            if mini is None or d < mini:
                mini = d
                para = (tochki[i], tochki[j])
    print('Минимальное расстояние:', mini, 'между', para)


if __name__ == "__main__":
    import argparse

    variants = {0: var0, 1: var1, 2: var2, 3: var3, 4: var4, 5: var5, 6: var6, 7: var7, 9: var9, 10: var10, 11: var11, 12: var12, 13: var13, 14: var14, 15: var15}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", type=int, choices=variants)
    variants[parser.parse_args().variant]()

