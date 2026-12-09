"""Практическая работа 3. Функции и ввод данных."""

import argparse
from decimal import Decimal


def task_1():
    first = Decimal(input())
    second = Decimal(input())
    third = Decimal(input())
    print(first + second + third)


def task_2():
    a = Decimal(input())
    b = Decimal(input())
    print(a * b / 2)


def task_3():
    minutes_since_midnight = int(input()) % (24 * 60)
    hours, minutes = divmod(minutes_since_midnight, 60)
    print(hours, minutes)


def task_4():
    def lace_length(a, b, l, n):
        return (2 * n - 1) * a + 2 * (n - 1) * b + 2 * l
    if __name__ == '__main__':
        a = int(input())
        b = int(input())
        l = int(input())
        n = int(input())
        print(lace_length(a, b, l, n))


def task_5():
    def minimum(a, b, c):
        return min(a, b, c)
    if __name__ == '__main__':
        from decimal import Decimal
        a = Decimal(input())
        b = Decimal(input())
        c = Decimal(input())
        print(minimum(a, b, c))


def task_6():
    def same_color(column1, row1, column2, row2):
        return (column1 + row1) % 2 == (column2 + row2) % 2
    if __name__ == '__main__':
        column1 = int(input())
        row1 = int(input())
        column2 = int(input())
        row2 = int(input())
        print('Да' if same_color(column1, row1, column2, row2) else 'Нет')


def task_7():
    def is_leap_year(year):
        return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
    if __name__ == '__main__':
        print('Да' if is_leap_year(int(input())) else 'Нет')


def task_8():
    def matching_count(a, b, c):
        if a == b == c:
            return 3
        if a == b or a == c or b == c:
            return 2
        return 0
    if __name__ == '__main__':
        a = int(input())
        b = int(input())
        c = int(input())
        print(matching_count(a, b, c))


def task_9():
    def can_break(n, m, k):
        return 0 < k < n * m and (k % n == 0 or k % m == 0)
    if __name__ == '__main__':
        n = int(input())
        m = int(input())
        k = int(input())
        print('Да' if can_break(n, m, k) else 'Нет')


if __name__ == "__main__":
    tasks = {1: task_1, 2: task_2, 3: task_3, 4: task_4, 5: task_5, 6: task_6, 7: task_7, 8: task_8, 9: task_9}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int, choices=tasks)
    tasks[parser.parse_args().number]()

