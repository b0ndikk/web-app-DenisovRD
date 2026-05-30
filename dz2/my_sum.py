# Задание 5: Функция сложения с произвольным количеством аргументов


def my_sum(*args):
    """Возвращает сумму произвольного количества чисел."""
    total = 0
    for x in args:
        total += x
    return total


if __name__ == '__main__':
    nums = list(map(float, input("Введите числа через пробел: ").split()))
    print(my_sum(*nums))
