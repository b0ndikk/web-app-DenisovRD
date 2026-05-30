# Задание 10: Числа Фибоначчи


def fibonacci(n):
    """Генерирует список первых n чисел Фибоначчи начиная с 0."""
    fibs = []
    a, b = 0, 1
    for _ in range(n):
        fibs.append(a)
        a, b = b, a + b
    return fibs

def cube(x):
    return x ** 3

if __name__ == '__main__':
    n = int(input("Введите n: "))
    fibs = fibonacci(n)
    cubed = list(map(cube, fibs))
    print(cubed)
