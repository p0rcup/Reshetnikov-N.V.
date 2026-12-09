"""Практическая работа 9. Матрицы."""

def vvod_matricy(n, m, tip=int):
    if n < 1 or m < 1:
        raise ValueError('Размеры матрицы должны быть положительными.')
    A = []
    for i in range(n):
        stroka = []
        for j in range(m):
            print('Введите [', i, ',', j, '] элемент')
            stroka.append(tip(input()))
        A.append(stroka)
    return A

def vyvod(A, nazvanie=''):
    if nazvanie:
        print(nazvanie)
    for stroka in A:
        print(' '.join(map(str, stroka)))

def razmery():
    n = int(input('Введите количество строк: '))
    m = int(input('Введите количество столбцов: '))
    return n, m

def var0():
    m, n = razmery()
    A = vvod_matricy(m, n)
    B = []
    for i in range(m):
        stroka = []
        for j in range(n):
            if A[i][j] > 0:
                stroka.append(1)
            else:
                stroka.append(0)
        B.append(stroka)
    vyvod(A, 'Исходный массив:')
    vyvod(B, 'Новый массив:')

def var1():
    n, m = razmery()
    B = vvod_matricy(n, m)
    vyvod(B, 'Исходная матрица:')
    for stroka in B:
        imax = stroka.index(max(stroka))
        stroka[0], stroka[imax] = stroka[imax], stroka[0]
        imin = stroka.index(min(stroka))
        stroka[-1], stroka[imin] = stroka[imin], stroka[-1]
    vyvod(B, 'Результат:')

def var2():
    n, m = razmery()
    A = vvod_matricy(n, m)
    for stroka in A:
        stroka[0], stroka[-1] = stroka[-1], stroka[0]
    vyvod(A, 'Результат:')

def var3():
    n, m = razmery()
    A = vvod_matricy(n, m, float)
    mi, mj = 0, 0
    for i in range(n):
        for j in range(m):
            if A[i][j] > A[mi][mj]:
                mi, mj = i, j
    A[0], A[mi] = A[mi], A[0]
    for stroka in A:
        stroka[0], stroka[mj] = stroka[mj], stroka[0]
    vyvod(A, 'Результат:')

def var4():
    n = int(input('Порядок матрицы: '))
    A = vvod_matricy(n, n)
    for i in range(n):
        for j in range(n):
            if A[i][j] > 0:
                A[i][j] = 1
            else:
                A[i][j] = 0
    print('Нижняя треугольная матрица:')
    for i in range(n):
        print(' '.join(str(A[i][j]) for j in range(i + 1)))

def var5():
    n, m = razmery()
    A = vvod_matricy(n, m, float)
    B = [stroka[:] for stroka in A]
    for stroka in B:
        mn = min(stroka)
        k = stroka.index(mn)
        if mn % 2 == 0:
            stroka[k] = 0
        else:
            stroka[k] = 1
    vyvod(B, 'Новая матрица:')

def var6():
    n = int(input('Порядок матрицы (нечётный): '))
    A = vvod_matricy(n, n, float)
    c = n // 2
    bi, bj = 0, 0
    luchshii = None
    for i in range(n):
        for j in range(n):
            if i == j or i + j == n - 1:
                if luchshii is None or A[i][j] > luchshii:
                    luchshii = A[i][j]
                    bi, bj = i, j
    A[bi][bj], A[c][c] = A[c][c], A[bi][bj]
    vyvod(A, 'Результат:')

def var7():
    n = int(input('Порядок матрицы: '))
    A = vvod_matricy(n, n, float)
    diag = []
    for i in range(n):
        diag.append(A[i][i])
    sled = sum(diag)
    print('Диагональ:', diag, 'След:', sled)
    if sled == 0:
        print('След равен 0, делить нельзя')
        return
    for i in range(n):
        if (i + 1) % 2 == 0:  # строки считаем с 1
            for j in range(n):
                A[i][j] = A[i][j] / sled
    vyvod(A, 'Результат:')

def var8():
    n = int(input('Порядок матрицы: '))
    A = vvod_matricy(n, n)
    T = []
    for i in range(n):
        T.append([A[j][i] for j in range(n)])
    vyvod(T, 'Транспонированная матрица:')

def var9():
    n = int(input('Порядок матрицы: '))
    A = vvod_matricy(n, n, float)
    mi, mj = 0, 0
    for i in range(n):
        for j in range(n):
            if abs(A[i][j]) > abs(A[mi][mj]):
                mi, mj = i, j
    B = []
    for i in range(n):
        if i != mi:
            B.append([A[i][j] for j in range(n) if j != mj])
    vyvod(B, 'Матрица порядка n-1:')

def var10():
    M, N = razmery()
    D = vvod_matricy(M, N)
    k = int(input('k (от 1 до M): ')) - 1
    if not 0 <= k < M:
        raise ValueError('Номер строки вне матрицы.')
    poryadok = sorted(range(N), key=lambda j: D[k][j])
    R = [[D[i][j] for j in poryadok] for i in range(M)]
    vyvod(R, 'Результат:')

def var11():
    n, m = razmery()
    A = vvod_matricy(n, m)
    minimum = None
    nomer = -1
    for j in range(m):
        stolbec = [A[i][j] for i in range(n)]
        if all(abs(x) <= 10 for x in stolbec):
            p = 1
            for x in stolbec:
                p *= x
            if minimum is None or p < minimum:
                minimum = p
                nomer = j
    if nomer == -1:
        print('Подходящих столбцов нет')
        return
    if nomer + 1 < m:
        sosed = nomer + 1
    else:
        sosed = nomer - 1
    if sosed < 0:
        print('Соседнего столбца нет')
        return
    for stroka in A:
        stroka[nomer], stroka[sosed] = stroka[sosed], stroka[nomer]
    print('Минимальное произведение:', minimum, 'в столбце', nomer + 1)
    vyvod(A, 'Результат:')

def var12():
    n, m = razmery()
    A = vvod_matricy(n, m, float)
    poslednyaya = A[-1][:]
    for i in range(n - 1):
        for j in range(m):
            A[i][j] -= poslednyaya[j]
    vyvod(A, 'Результат:')

def var13():
    n, m = razmery()
    A = vvod_matricy(n, m)
    imax, jmax = 0, 0
    imin, jmin = 0, 0
    for i in range(n):
        for j in range(m):
            if A[i][j] > A[imax][jmax]:
                imax, jmax = i, j
            if A[i][j] < A[imin][jmin]:
                imin, jmin = i, j
    A[imax][jmax], A[imin][jmin] = A[imin][jmin], A[imax][jmax]
    vyvod(A, 'Результат:')

def var14():
    n = int(input('n: '))
    A = [[0] * n for i in range(n)]
    verh, niz, levo, pravo = 0, n - 1, 0, n - 1
    k = 1
    while verh <= niz and levo <= pravo:
        for j in range(levo, pravo + 1):
            A[verh][j] = k
            k += 1
        verh += 1
        for i in range(verh, niz + 1):
            A[i][pravo] = k
            k += 1
        pravo -= 1
        if verh <= niz:
            for j in range(pravo, levo - 1, -1):
                A[niz][j] = k
                k += 1
            niz -= 1
        if levo <= pravo:
            for i in range(niz, verh - 1, -1):
                A[i][levo] = k
                k += 1
            levo += 1
    shirina = len(str(n * n))
    for stroka in A:
        print(' '.join(str(x).rjust(shirina) for x in stroka))

def var15():
    n, m = razmery()
    A = vvod_matricy(n, m)
    luchshaya = None
    for stroka in A:
        if all(x % 2 != 0 for x in stroka):
            s = sum(abs(x) for x in stroka)
            if luchshaya is None or s > luchshaya[0]:
                luchshaya = (s, stroka)
    if luchshaya is None:
        print('Строк только из нечётных элементов нет')
    else:
        print('Строка:', luchshaya[1], 'сумма модулей =', luchshaya[0])


def first0():
    matrix = vvod_matricy(3, 3)
    print("Максимум третьего столбца:", max(row[2] for row in matrix))
    print("Максимум второй строки:", max(matrix[1]))


def first1():
    n = int(input("Порядок матрицы: "))
    matrix = vvod_matricy(n, n)
    values = [x for i, row in enumerate(matrix) for x in row[i + 1:] if x > 0]
    print("Сумма:", sum(values), "Количество:", len(values))


def first2():
    n = int(input("Порядок матрицы: "))
    matrix = vvod_matricy(n, n)
    totals = {sum(row) for row in matrix}
    totals.update(sum(column) for column in zip(*matrix))
    print("Магический квадрат:", "да" if len(totals) == 1 else "нет")


def first3():
    n = int(input("Порядок матрицы: "))
    matrix = vvod_matricy(n, n)
    symmetric = all(row == list(column) for row, column in zip(matrix, zip(*matrix)))
    print("Симметричная матрица:", "да" if symmetric else "нет")


def first4():
    matrix = vvod_matricy(*razmery())
    largest = max(matrix, key=sum)
    smallest = min(matrix, key=sum)
    print("Наибольшая сумма:", sum(largest), "Строка:", largest)
    print("Наименьшая сумма:", sum(smallest), "Строка:", smallest)


def first5():
    matrix = vvod_matricy(*razmery(), float)
    vyvod([sorted(row) for row in matrix], "Отсортированные строки:")


def first6():
    n = int(input("Порядок матрицы: "))
    matrix = vvod_matricy(n, n)
    print("Максимумы строк:", [max(row) for row in matrix])
    print("Минимумы столбцов:", [min(column) for column in zip(*matrix)])


def first7():
    n = int(input("Порядок матрицы: "))
    print("Верхний треугольник с диагональю по строкам:")
    matrix = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            matrix[i][j] = matrix[j][i] = float(input())
    vyvod(matrix, "Восстановленная матрица:")


def first8():
    n = int(input("Порядок матрицы: "))
    matrix = vvod_matricy(n, n, float)
    k = int(input("Номер строки: ")) - 1
    if not 0 <= k < n:
        raise ValueError("Номер строки вне матрицы.")
    divisor = matrix[k][k]
    if divisor == 0:
        print("Диагональный элемент равен нулю.")
        return
    matrix[k] = [value / divisor for value in matrix[k]]
    vyvod(matrix, "Результат:")


def first9():
    n = int(input("Порядок матрицы: "))
    matrix = vvod_matricy(n, n)
    k = int(input("Делитель k: "))
    if k == 0:
        raise ValueError("Делитель должен быть ненулевым.")
    multiples = [value for row in matrix for value in row if value % k == 0]
    print("Количество кратных:", len(multiples))
    print("Наибольшее кратное:", max(multiples, default="нет"))


def first10():
    matrix = vvod_matricy(*razmery(), float)
    ordered = [row for row in matrix if row == sorted(row) or row == sorted(row, reverse=True)]
    print("Максимум:", max((max(row) for row in ordered), default="нет упорядоченных строк"))


def first11():
    n = int(input("Порядок матрицы: "))
    matrix = vvod_matricy(n, n, float)
    print("Сумма элементов строки:", sum(min(matrix, key=min)))


def first12():
    n = int(input("Порядок матрицы: "))
    matrix = vvod_matricy(n, n, float)
    print("Номера строк:", [i for i, (row, column) in enumerate(zip(matrix, zip(*matrix)), 1)
                           if row == list(column)])


def first13():
    matrix = vvod_matricy(*razmery(), float)
    print("Минимумы чётных строк:", [min(row) for row in matrix[1::2]])


def first14():
    n = int(input("Порядок матрицы: "))
    matrix = vvod_matricy(n, n, float)
    m = int(input("Номер строки: ")) - 1
    if not 0 <= m < n:
        raise ValueError("Номер строки вне матрицы.")
    largest = max(range(n), key=lambda i: matrix[i][i])
    matrix[m], matrix[largest] = matrix[largest], matrix[m]
    vyvod(matrix, "Результат:")


def first15():
    matrix = vvod_matricy(*razmery(), float)
    c = float(input("Искомое число c: "))
    d = float(input("Множитель d: "))
    rows = [i for i, row in enumerate(matrix) if c in row]
    print("Номера строк:", [i + 1 for i in rows])
    for i in rows:
        matrix[i] = [value * d for value in matrix[i]]
    vyvod(matrix, "Результат:")


def solve(variant, exercise):
    if not 0 <= variant <= 15 or exercise not in (1, 2):
        raise ValueError("Вариант должен быть от 0 до 15, номер задачи — 1 или 2.")
    function_name = f"first{variant}" if exercise == 1 else f"var{variant}"
    globals()[function_name]()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Практическая работа 9. Матрицы")
    parser.add_argument("variant", type=int, choices=range(16), help="номер варианта")
    parser.add_argument("exercise", type=int, choices=(1, 2), help="номер задачи")
    args = parser.parse_args()
    solve(args.variant, args.exercise)

