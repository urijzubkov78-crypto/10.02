"""Задание 4.
Вычислить сумму ряда: 1 - 2 + 3 - 4 + ... + (-1)^(n+1) * n
"""

n = int(input("Введите натуральное число n: "))

if n <= 0:
    print("Ошибка: n должно быть натуральным числом")
else:
    series_sum = 0
    for i in range(1, n + 1):
        if i % 2 == 1:
            series_sum += i
        else:
            series_sum -= i

    print(f"Сумма ряда для n = {n}: {series_sum}")
