"""Практическая работа 4. Цикл for."""

import argparse


def task_1():
    a, b = int(input()), int(input())
    for number in range(a, b + 1):
        print(number)


def task_2():
    a, b = int(input()), int(input())
    step = 1 if a < b else -1
    for number in range(a, b + step, step):
        print(number)


def task_3():
    a, b = int(input()), int(input())
    for number in range(a if a % 2 else a - 1, b - 1, -2):
        print(number)


def task_4():
    print(sum(int(input()) for _ in range(int(input()))))


def task_5():
    print(sum(number ** 3 for number in range(1, int(input()) + 1)))


def task_6():
    result = 1
    for number in range(1, int(input()) + 1):
        result *= number
    print(result)


def task_7():
    factorial, total = 1, 0
    for number in range(1, int(input()) + 1):
        factorial *= number
        total += factorial
    print(total)


def task_8():
    line = ""
    for number in range(1, int(input()) + 1):
        line += str(number)
        print(line)


def fibonacci_sum(count, start=1):
    previous, current = 0, 1
    total = 0
    for position in range(1, start + count):
        if position >= start:
            total += previous
        previous, current = current, previous + current
    return total


def task_9():
    print(fibonacci_sum(int(input())))


def task_10():
    count, start = int(input()), int(input())
    print(fibonacci_sum(count, start))


if __name__ == "__main__":
    tasks = {1: task_1, 2: task_2, 3: task_3, 4: task_4, 5: task_5, 6: task_6, 7: task_7, 8: task_8, 9: task_9, 10: task_10}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int, choices=tasks)
    tasks[parser.parse_args().number]()

