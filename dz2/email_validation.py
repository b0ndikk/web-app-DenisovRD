import re

# Задание 9: Валидация адресов электронной почты


def fun(email):
    """Возвращает True если email корректен, иначе False."""
    pattern = r'^[a-zA-Z0-9_\-]+@[a-zA-Z0-9]+\.[a-zA-Z]{1,3}$'
    return bool(re.match(pattern, email))

def filter_mail(emails):
    return list(filter(fun, emails))

if __name__ == '__main__':
    n = int(input("Введите количество адресов: "))
    emails = [input() for _ in range(n)]
    valid = sorted(filter_mail(emails))
    print(valid)
