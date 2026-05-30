import sys

# Задание 6: Аргументы командной строки
# Пример вызова: python3 my_sum_argv.py 1 2 3 4 5

def my_sum_argv():
    try:
        numbers = [float(x) for x in sys.argv[1:]]
        result = sum(numbers)
        if result == int(result):
            print(int(result))
        else:
            print(result)
    except ValueError:
        print("Ошибка")

if __name__ == '__main__':
    my_sum_argv()
