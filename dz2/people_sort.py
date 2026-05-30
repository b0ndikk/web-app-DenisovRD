# Задание 14: Сортировка списка


def format_person(name, surname, gender):
    prefix = "Mr." if gender == "M" else "Ms."
    return f"{prefix} {name} {surname}"


def people_sort(people):
    """
    people: список кортежей (name, surname, age, gender)
    Возвращает список строк, отсортированных по возрасту (стабильно).
    """
    # ensure age is cast to int for sorting
    sorted_people = sorted(people, key=lambda p: int(p[2]))
    return [format_person(p[0], p[1], p[3]) for p in sorted_people]

def name_format(people):
    return people_sort(people)


if __name__ == '__main__':
    n = int(input("Введите количество человек: "))
    people = []
    for _ in range(n):
        parts = input().split()
        name, surname, age, gender = parts[0], parts[1], int(parts[2]), parts[3]
        people.append((name, surname, age, gender))
    for line in people_sort(people):
        print(line)
