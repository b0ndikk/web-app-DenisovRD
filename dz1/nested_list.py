n = int(input("Введите количество студентов: "))
students = []

for _ in range(n):
    name = input("  Введите имя студента: ")
    grade = float(input("  Введите оценку: "))
    students.append([name, grade])

grades = sorted(set([student[1] for student in students]))
second_lowest = grades[1]

names = [student[0] for student in students if student[1] == second_lowest]
names.sort()

for name in names:
    print(name)