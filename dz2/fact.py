import time

# Задание 1: Вычисление факториала


def fact_rec(n):
    """Рекурсивное вычисление факториала."""
    if n <= 1:
        return 1
    return n * fact_rec(n - 1)


def fact_it(n):
    """Итерационное вычисление факториала."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# Сравнение скорости:
# При n=1000: fact_it работает примерно в 2-3 раза быстрее fact_rec,
# так как рекурсия требует дополнительных затрат на создание стековых фреймов.
# При больших значениях n рекурсия также упирается в лимит глубины рекурсии Python.

if __name__ == '__main__':
    n = int(input("Введите n: "))

    t0 = time.perf_counter()
    res_rec = fact_rec(n)
    t1 = time.perf_counter()
    res_it = fact_it(n)
    t2 = time.perf_counter()

    print(f"fact_rec({n}) = {res_rec}")
    print(f"fact_it({n})  = {res_it}")
    print(f"Время рекурсии:  {t1 - t0:.6f} с")
    print(f"Время итерации:  {t2 - t1:.6f} с")
