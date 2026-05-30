import re

# Задание 13: Форматирование номера телефона


def format_phone(raw):
    """Нормализует телефон к формату +7 (xxx) xxx-xx-xx."""
    digits = re.sub(r'\D', '', raw)
    # Убираем префикс: 8, +7, 0 или просто 10-значный номер
    if len(digits) == 11:
        digits = digits[1:]  # убираем первую цифру (8 или 7)
    elif len(digits) == 10:
        pass  # уже 10 цифр
    # digits теперь 10 цифр
    return f"+7 ({digits[0:3]}) {digits[3:6]}-{digits[6:8]}-{digits[8:10]}"


def sort_phone(phones):
    sorted_phones = sorted(phones, key=lambda p: re.sub(r'\D', '', p)[-10:])
    return [format_phone(p) for p in sorted_phones]

if __name__ == '__main__':
    n = int(input("Введите количество номеров: "))
    phones = [input() for _ in range(n)]
    for p in sort_phone(phones):
        print(p)
