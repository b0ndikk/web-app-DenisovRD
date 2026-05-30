# Задание 3: Сумма и разность


def sum_and_sub(a, b):
    """Возвращает сумму и разность двух чисел."""
    return a + b, a - b


if __name__ == '__main__':
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    s, d = sum_and_sub(a, b)
    print(f"Сумма: {s}, Разность: {d}")
