"""Задание 3.
Найти в натуральном числе n сумму цифр, которые меньше 5.
"""


def sum_digits_less_than_five(n: int) -> int:
    """Возвращает сумму цифр числа n, которые меньше 5."""
    if n <= 0:
        raise ValueError("n должно быть натуральным числом")

    total = 0
    temp = n

    while temp > 0:
        digit = temp % 10
        if digit < 5:
            total += digit
        temp //= 10

    return total


def main() -> None:
    n = int(input("Введите натуральное число n: "))

    if n <= 0:
        print("Ошибка: n должно быть натуральным числом")
        return

    total = sum_digits_less_than_five(n)
    print(f"Сумма цифр числа {n}, которые меньше 5: {total}")


if __name__ == "__main__":
    main()
