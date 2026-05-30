# Задание 2: Данные сотрудника


def show_employee(name, salary=100000):
    """Возвращает строку с данными сотрудника."""
    return f"{name}: {salary} ₽"


if __name__ == '__main__':
    name = input("Введите имя сотрудника: ")
    salary_input = input("Введите зарплату (Enter — 100000): ")
    if salary_input.strip():
        print(show_employee(name, int(salary_input)))
    else:
        print(show_employee(name))
