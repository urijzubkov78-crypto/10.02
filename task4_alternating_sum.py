"""Задание 4.
Вычислить сумму ряда: 1 - 2 + 3 - 4 + ... + (-1)^(n+1) * n
"""


def alternating_series_sum(n: int) -> int:
    """Возвращает сумму ряда 1 - 2 + 3 - 4 + ... + (-1)^(n+1) * n."""
    if n <= 0:
        raise ValueError("n должно быть натуральным числом")

    series_sum = 0
    for i in range(1, n + 1):
        if i % 2 == 1:
            series_sum += i
        else:
            series_sum -= i
    return series_sum


def main() -> None:
    n = int(input("Введите натуральное число n: "))

    if n <= 0:
        print("Ошибка: n должно быть натуральным числом")
        return

    print(f"Сумма ряда для n = {n}: {alternating_series_sum(n)}")


if __name__ == "__main__":
    main()
