"""Задание 2.
Даны целые a и b (a <= b). Вывести все нечётные числа от a до b включительно.
"""


def odd_numbers_in_range(a: int, b: int) -> list[int]:
    """Возвращает список нечётных чисел на отрезке [a, b]."""
    if a > b:
        raise ValueError("Должно выполняться условие a <= b")

    first = a if a % 2 != 0 else a + 1
    return list(range(first, b + 1, 2))


def main() -> None:
    a = int(input("Введите a: "))
    b = int(input("Введите b: "))

    if a > b:
        print("Ошибка: должно выполняться условие a <= b")
        return

    print("Нечётные числа на отрезке:")
    for num in odd_numbers_in_range(a, b):
        print(num)


if __name__ == "__main__":
    main()
