"""Практическая работа 10. Ввод и вывод через файлы."""

import argparse
import contextlib
import io
import re
import sys
from pathlib import Path
from unittest.mock import patch

import zadanie9 as z9


def solve_variant(variant, data):
    sections = re.split(r"\n\s*\n", data.strip())
    if len(sections) != 2 or any(not section.strip() for section in sections):
        raise ValueError("Введите данные двух задач, разделив их одной пустой строкой.")
    result = []
    for exercise, section in enumerate(sections, 1):
        values = iter(section.split())

        def read_value(prompt=""):
            value = next(values, None)
            if value is None:
                raise ValueError("Во входном файле недостаточно значений.")
            return value

        output = io.StringIO()
        with (
            patch.object(z9, "input", read_value, create=True),
            patch.object(z9, "print", silent_matrix_prompt, create=True),
            contextlib.redirect_stdout(output),
        ):
            z9.solve(variant, exercise)
        if next(values, None) is not None:
            raise ValueError(f"Во входном файле есть лишние значения для задачи {exercise}.")
        result.append(f"Задача {exercise}\n{output.getvalue().rstrip()}")
    return "\n\n".join(result)


def solve_from_file(variant, source, destination):
    data = source.read_text(encoding="utf-8-sig")
    if variant == "all":
        parts = re.split(r"(?m)^\[([0-9]+)\]\s*$", data.strip())
        if parts[0].strip() or parts[1::2] != [str(i) for i in range(1, 16)]:
            raise ValueError("Ожидаются разделы [1]–[15] в порядке возрастания.")
        result = "\n\n".join(
            f"Вариант {number}\n{solve_variant(int(number), section)}"
            for number, section in zip(parts[1::2], parts[2::2])
        )
    else:
        result = solve_variant(int(variant), data)
    destination.write_text(result + "\n", encoding="utf-8")


def silent_matrix_prompt(*values, **options):
    if not values or values[0] != "Введите [":
        print(*values, **options)


def main():
    parser = argparse.ArgumentParser(description="Практическая работа 10. Файлы")
    parser.add_argument("variant", nargs="?", default="all", choices=["all", *map(str, range(16))])
    parser.add_argument("source", type=Path, nargs="?", default=Path(__file__).with_name("Решетников Николай Владимирович_у-263_vvod.txt"))
    parser.add_argument("destination", type=Path, nargs="?", default=Path(__file__).with_name("Решетников Николай Владимирович_у-263_vivod.txt"))
    args = parser.parse_args()
    try:
        solve_from_file(args.variant, args.source, args.destination)
    except (ValueError, OSError, IndexError) as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()

