import os
import sys

# Задание 8: Рекурсивный поиск файла
# Пример вызова: python3 file_search.py filename.txt


def find_file(filename, start_dir):
    """Рекурсивно ищет файл начиная с start_dir. Возвращает путь или None."""
    for root, dirs, files in os.walk(start_dir):
        if filename in files:
            return os.path.join(root, filename)
    return None


def search_file(target, start_dir):
    result = find_file(target, start_dir)
    if result:
        print("Файл найден")
        with open(result, 'r', encoding='utf-8', errors='replace') as f:
            for i, line in enumerate(f):
                if i >= 5:
                    break
                print(line, end='')
    else:
        print(f"Файл {target} не найден")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Использование: python3 file_search.py <имя_файла>")
        sys.exit(1)

    target = sys.argv[1]
    start = os.path.dirname(os.path.abspath(__file__))
    search_file(target, start)
