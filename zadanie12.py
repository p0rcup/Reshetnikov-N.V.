"""Практическая работа 12. Рекурсия."""

def digit_sum(number):
    """Блок А, задача 4. Рекурсивно сложить цифры числа."""
    if number < 10:
        return number
    return number % 10 + digit_sum(number // 10)


def sequence_maximum():
    """Блок Б, задача 1. Прочитать числа до 0 и найти максимум."""
    number = int(input())
    if number == 0:
        return 0
    return max(number, sequence_maximum())


def main():
    exercise = input("Блок (А или Б): ").strip().upper()
    if exercise in ("А", "A"):
        number = int(input("Натуральное число: "))
        if number < 1:
            raise SystemExit("Введите натуральное число.")
        print("Сумма цифр:", digit_sum(number))
    elif exercise in ("Б", "B"):
        print("Вводите натуральные числа по одному на строку. Завершите ввод нулём.")
        print("Максимум:", sequence_maximum())
    else:
        raise SystemExit("Выберите А или Б.")


if __name__ == "__main__":
    main()

