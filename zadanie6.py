"""Практическая работа 6. Строки."""

import argparse


def task_1():
    text = input('Введите текст: ').lower()
    count = 0
    for word in text.split():
        if word[0] == 'е':
            count += 1
    print(count)


def task_2():
    s = input('Введите строку: ')
    count = s.count(':')
    s = s.replace(':', '%')
    print(s)
    print('Замен:', count)


def task_3():
    s = input('Введите строку: ')
    count = s.count('.')
    s = s.replace('.', '')
    print(s)
    print('Удалено символов:', count)


def task_4():
    s = input('Введите строку: ')
    count = s.count('а')
    s = s.replace('а', 'о')
    print(s)
    print('Замен:', count)
    print('Символов в строке:', len(s))


def task_5():
    s = input('Введите строку: ')
    print(s.lower())


def task_6():
    s = input('Введите строку: ')
    count = s.count('а')
    s = s.replace('а', '')
    print(s)
    print('Удалено символов:', count)


def task_7():
    s = input('Введите строку: ')
    half = len(s) // 2
    first_part = s[:half].replace('п', '*')
    print(first_part + s[half:])


def task_8():
    s = input('Введите строку: ')
    words = s.replace('.', ' ').split()
    print(len(words))


def task_9():
    text = input('Введите текст: ').lower()
    word = input('Введите слово: ').lower()
    count = 0
    for w in text.split():
        if w.strip('.,!?;:') == word:
            count += 1
    print(count)


def task_10():
    s = input('Введите предложение: ')
    result = []
    for w in s.split():
        result.append(w[0].upper() + w[1:])
    print(' '.join(result))


def task_11():
    s = input('Введите строку: ')
    best = 0
    current = 0
    for ch in s:
        if ch == 'н':
            current += 1
            if current > best:
                best = current
        else:
            current = 0
    print('Самая длинная серия «н»:', best)
    print(s.replace('!', '.'))


def task_12():
    s = input('Введите строку: ')
    for w in s.split():
        w = w.strip('.,!?;:')
        if w != '' and w[-1].lower() == 'я':
            print(w)


def task_13():
    s = input('Введите строку: ')
    start = s.index('(')
    end = s.index(')')
    print(s[start + 1:end])


def task_14():
    s = input('Введите строку: ')
    for w in s.split():
        w = w.strip('.,!?;:')
        if w != '' and (w[0].lower() == 'а' or w[-1].lower() == 'я'):
            print(w)


def task_15():
    s = input('Введите текст: ')
    print(s.lower().count('т'))


if __name__ == "__main__":
    tasks = {1: task_1, 2: task_2, 3: task_3, 4: task_4, 5: task_5, 6: task_6, 7: task_7, 8: task_8, 9: task_9, 10: task_10, 11: task_11, 12: task_12, 13: task_13, 14: task_14, 15: task_15}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int, choices=tasks)
    tasks[parser.parse_args().number]()

