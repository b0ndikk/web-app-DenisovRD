import functools
import datetime

# Задание 17: Декоратор для логирования


def function_logger(filepath):
    """Декоратор, логирующий вызовы функции в указанный файл."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start_time = datetime.datetime.now()
            result = func(*args, **kwargs)
            end_time = datetime.datetime.now()
            duration = end_time - start_time

            with open(filepath, 'a', encoding='utf-8') as f:
                f.write(f"{func.__name__}\n")
                f.write(f"{start_time}\n")
                if args:
                    f.write(f"{args}\n")
                if kwargs:
                    f.write(f"{kwargs}\n")
                f.write(f"{result if result is not None else '-'}\n")
                f.write(f"{end_time}\n")
                f.write(f"{duration}\n")
                f.write("\n")
            return result
        return wrapper
    return decorator


if __name__ == '__main__':
    @function_logger('test.log')
    def greeting_format(name):
        return f'Hello, {name}!'

    greeting_format('John')
    print("Лог записан в test.log")
