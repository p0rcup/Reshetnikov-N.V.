"""Практическая работа 2. Вычисление математических выражений."""

import argparse
import math


def task_1():
    x = 14.26
    y = -1.22
    z = 0.035
    s = 2 * math.cos(x - 2 / 3) / (0.5 + math.sin(y) ** 2) * (1 + z ** 2 / (3 - z ** 2 / 5))
    print('s =', s)


def task_2():
    x = -4.5
    y = 7.5e-05
    z = -84.5
    s = (9 + (x - y) ** 2) ** (1 / 3) / (x ** 2 + y ** 2 + 2) - math.exp(abs(x - y)) * math.tan(z) ** 3
    print('s =', s)


def task_3():
    x = 0.0374
    y = -0.825
    z = 16.0
    s = (9 + (x - y) ** 2) ** (1 / 3) / (x ** 2 + y ** 2 + 2) - math.exp(abs(x - y)) * math.tan(z) ** 3
    print('s =', s)


def task_4():
    x = 4000.0
    y = -0.875
    z = -0.000475
    s = abs(math.cos(x) - math.cos(y)) ** (1 + 2 * math.sin(y) ** 2) * (1 + z + z ** 2 / 2 + z ** 3 / 3 + z ** 4 / 4)
    print('s =', s)


def task_5():
    x = -15.246
    y = 0.04642
    z = 21
    s = math.log(y ** (-math.sqrt(abs(x)))) * (x - y / 2) + math.sin(math.atan(z)) ** 2
    print('s =', s)


def task_6():
    x = 0.01655
    y = -2.75
    z = 0.15
    s = math.sqrt(10 * (x ** (1 / 3) + x ** (y + 2))) * (math.asin(z) ** 2 - abs(x - y))
    print('s =', s)


def task_7():
    x = 0.1722
    y = 6.33
    z = 0.000325
    s = 5 * math.atan(x) - 1 / 4 * math.acos(x) * (x + 3 * abs(x - y) + x ** 2) / (abs(x - y) * z + x ** 2)
    print('s =', s)


def task_8():
    x = -0.02235
    y = 2.23
    z = 15.221
    s = math.exp(abs(x - y)) * abs(x - y) ** (x + y) / (math.atan(x) + math.atan(z)) + (x ** 6 + math.log(y) ** 2) ** (1 / 3)
    print('s =', s)


def task_9():
    x = 182.5
    y = 18.225
    z = -0.03298
    s = abs(x ** z - (y / x) ** (1 / 3)) + (y - x) * (math.cos(y) - z / (y - x)) / (1 + (y - x) ** 2)
    print('s =', s)


def task_10():
    x = 0.03981
    y = -1625.0
    z = 0.512
    s = 2 ** (-x) * math.sqrt(x + abs(y) ** (1 / 3)) * math.exp((x - 1 / math.sin(z)) / 3)
    print('s =', s)


def task_11():
    x = 6.251
    y = 0.827
    z = 25.001
    s = y ** math.sqrt(abs(x)) + math.cos(y) ** 3 * (abs(x - y) * (1 + math.sin(z) ** 2 / math.sqrt(x + y))) / (math.exp(abs(x - y)) + x / 2)
    print('s =', s)


def task_12():
    x = 3.251
    y = 0.325
    z = 4.66e-05
    s = 2 ** y ** x + (3 ** y) ** y - y * (math.atan(z) - 1 / 3) / (abs(x) + 1 / (y ** 2 + 1))
    print('s =', s)


def task_13():
    x = 17.421
    y = 0.010365
    z = 82800.0
    s = (y ** (1 / 3) + (x - 1) ** (1 / 3)) / (abs(x - y) * (math.sin(z) ** 2 + math.tan(z)))
    print('s =', s)


def task_14():
    x = 1.23
    y = 15.4
    z = 252.0
    s = y ** (x + 1) / (abs(y - 2) ** (1 / 3) + 3) + (x + y / 2) / (2 * abs(x + y)) * (x + 1) ** (-1 / math.sin(z))
    print('s =', s)


def task_15():
    x = 2.444
    y = 0.00869
    z = -130.0
    s = (x ** (y + 1) + math.exp(y - 1)) / (1 + x * abs(y - math.tan(z))) * (1 + abs(y - x)) + abs(y - x) ** 2 / 2 - abs(y - x) ** 3 / 3
    print('s =', s)


if __name__ == "__main__":
    tasks = {1: task_1, 2: task_2, 3: task_3, 4: task_4, 5: task_5, 6: task_6, 7: task_7, 8: task_8, 9: task_9, 10: task_10, 11: task_11, 12: task_12, 13: task_13, 14: task_14, 15: task_15}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int, choices=tasks)
    tasks[parser.parse_args().number]()


