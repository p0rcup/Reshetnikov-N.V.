"""Практическая работа 1. Основы программирования."""

import argparse


def task_1():
    print('Курс Основы программирования начался')


def task_2():
    print(16823 * 12302 % 3092)


def task_3():
    age = int(input('Возраст: '))
    name = input('Имя: ')
    if not 0 < age < 75:
        print('Некорректный возраст')
    elif name == 'Иван':
        print('Поступающего зовут Иван')
    elif age >= 16:
        print('Поздравляем вы поступили в ВГУИТ')
    else:
        print('Сначала нужно окончить школу!')
        print('Еще учиться в школе лет:', 16 - age)


def task_4():
    seconds = 200000
    days = seconds // 86400
    hours = seconds % 86400 // 3600
    minutes = seconds % 3600 // 60
    secs = seconds % 60
    print(f'{days}:{hours}:{minutes}:{secs}')


def task_5():
    n = '3'
    n = int(n)
    print(n + n ** 2 + n ** 3 + n ** 4 + n ** 5)


def task_6():
    x = 5
    y = 10
    x, y = (y, x)
    print(x, y)


def task_7():
    number = 8
    if number % 2 == 0:
        print('Число четное')
    else:
        print('Число нечетное')


if __name__ == "__main__":
    tasks = {1: task_1, 2: task_2, 3: task_3, 4: task_4, 5: task_5, 6: task_6, 7: task_7}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int, choices=tasks)
    tasks[parser.parse_args().number]()

