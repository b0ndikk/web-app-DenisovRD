import os
import sys

# Задание 7: Сортировка файлов
# Пример вызова: python3 files_sort.py /path/to/dir


def sort_files(directory):
    """Возвращает список файлов, сгруппированных и отсортированных по расширению."""
    entries = os.listdir(directory)
    files = [f for f in entries if os.path.isfile(os.path.join(directory, f))]

    # Группируем по расширению
    groups = {}
    for f in files:
        ext = os.path.splitext(f)[1]  # включая точку, или '' если нет расширения
        groups.setdefault(ext, []).append(f)

    result = []
    for ext in sorted(groups.keys()):
        for f in sorted(groups[ext]):
            result.append(f)
    return result


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Использование: python3 files_sort.py <путь_к_директории>")
        sys.exit(1)
    path = sys.argv[1]
    for filename in sort_files(path):
        print(filename)
