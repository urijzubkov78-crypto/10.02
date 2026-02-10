"""Задание 3.
Найти в натуральном числе n сумму цифр, которые меньше 5.
"""

n = int(input("Введите натуральное число n: "))

if n <= 0:
    print("Ошибка: n должно быть натуральным числом")
else:
    total = 0
    temp = n

    while temp > 0:
        digit = temp % 10
        if digit < 5:
            total += digit
        temp //= 10

    print(f"Сумма цифр числа {n}, которые меньше 5: {total}")
