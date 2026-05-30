import random
import math

# Задание 16: Метод Монте-Карло

# Оценка погрешности:
# n=100:      погрешность ~5-10%
# n=1000:     погрешность ~2-3%
# n=10000:    погрешность ~0.5-1%
# n=100000:   погрешность ~0.1-0.5%
# n=1000000:  погрешность ~0.05-0.1%
# Погрешность убывает пропорционально 1/sqrt(n)


def circle_square_mk(r, n):
    """
    Вычисляет площадь круга радиуса r методом Монте-Карло.
    n -- количество экспериментов.
    """
    inside = 0
    for _ in range(n):
        x = random.uniform(-r, r)
        y = random.uniform(-r, r)
        if x**2 + y**2 <= r**2:
            inside += 1
    square_area = (2 * r) ** 2
    return (inside / n) * square_area


if __name__ == '__main__':
    r = float(input("Введите радиус: "))
    n = int(input("Введите количество экспериментов: "))
    mk = circle_square_mk(r, n)
    exact = math.pi * r ** 2
    print(f"Монте-Карло:  {mk:.4f}")
    print(f"По формуле:   {exact:.4f}")
    print(f"Погрешность:  {abs(mk - exact) / exact * 100:.2f}%")
