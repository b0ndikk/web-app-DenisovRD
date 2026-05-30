import math

# Задание 15: Комплексные числа


def format_complex(c):
    """Форматирует комплексное число в вид A + Bi с двумя знаками."""
    re_part = c.real
    im_part = c.imag
    if im_part < 0:
        return f"{re_part:.2f}{im_part:.2f}i"
    else:
        return f"{re_part:.2f}+{im_part:.2f}i"


def complex_operations(c, d):
    """Возвращает строки результатов операций над двумя комплексными числами."""
    results = [
        format_complex(c + d),
        format_complex(c - d),
        format_complex(c * d),
        format_complex(c / d),
        f"{abs(c):.2f}+0.00i",
        f"{abs(d):.2f}+0.00i",
    ]
    return results


if __name__ == '__main__':
    a, b = map(float, input("Введите действительную и мнимую части C: ").split())
    e, f_ = map(float, input("Введите действительную и мнимую части D: ").split())
    C = complex(a, b)
    D = complex(e, f_)
    for line in complex_operations(C, D):
        print(line)
