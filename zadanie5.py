"""Практическая работа 5. Цикл while."""

import argparse


def task_1():
    n = int(input())
    i = 1
    while i * i <= n:
        print(i * i, end=' ')
        i += 1


def task_2():
    n = int(input())
    d = 2
    while n % d != 0:
        d += 1
    print(d)


def task_3():
    n = int(input())
    power = 1
    k = 0
    while power * 2 <= n:
        power *= 2
        k += 1
    print(k, power)


def task_4():
    x = float(input())
    y = float(input())
    day = 1
    while x < y:
        x *= 1.1
        day += 1
    print(day)


def task_5():
    count = 0
    n = int(input())
    while n != 0:
        count += 1
        n = int(input())
    print(count)


def task_6():
    total = 0
    count = 0
    n = int(input())
    while n != 0:
        total += n
        count += 1
        n = int(input())
    print(total / count)


def task_7():
    count = 0
    prev = int(input())
    while prev != 0:
        n = int(input())
        if n > prev:
            count += 1
        prev = n
    print(count)


def task_8():
    prev = int(input())
    current = 1
    best = 0
    while prev != 0:
        if current > best:
            best = current
        n = int(input())
        if n == prev:
            current += 1
        else:
            current = 1
        prev = n
    print(best)


if __name__ == "__main__":
    tasks = {1: task_1, 2: task_2, 3: task_3, 4: task_4, 5: task_5, 6: task_6, 7: task_7, 8: task_8}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int, choices=tasks)
    tasks[parser.parse_args().number]()

