import time

# Задание 4: Обработка списка

# Исходная функция
def process_list(arr):
    result = []
    for x in arr:
        if x % 2 == 0:
            result.append(x ** 2)
    return result


# List comprehension версия
def process_list_lc(arr):
    return [x ** 2 for x in arr if x % 2 == 0]


# Функция-генератор
def process_list_gen(arr):
    for x in arr:
        if x % 2 == 0:
            yield x ** 2


# Сравнение скорости:
# process_list и process_list_lc показывают схожее время,
# но list comprehension обычно чуть быстрее за счёт оптимизаций интерпретатора.
# process_list_gen работает ленивo — элементы вычисляются по запросу,
# что экономит память при больших списках, но не обязательно быстрее по CPU.
# При arr из 1000 элементов: lc ≈ на 10-20% быстрее исходной функции,
# генератор — сопоставим по времени при полной итерации.

if __name__ == '__main__':
    import random
    arr = [random.randint(0, 100) for _ in range(1000)]

    t0 = time.perf_counter()
    r1 = process_list(arr)
    t1 = time.perf_counter()
    r2 = process_list_lc(arr)
    t2 = time.perf_counter()
    r3 = list(process_list_gen(arr))
    t3 = time.perf_counter()

    print(f"process_list:     {t1 - t0:.6f} с")
    print(f"process_list_lc:  {t2 - t1:.6f} с")
    print(f"process_list_gen: {t3 - t2:.6f} с")
