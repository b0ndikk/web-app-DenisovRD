n = int(input("Введите количество оценок: "))
arr = list(map(int, input("Введите оценки через пробел: ").split()))

arr = sorted(set(arr))
if len(arr) >= 2:
    print(arr[-2])
else:
    print(arr[-1])