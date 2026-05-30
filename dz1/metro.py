n = int(input("Введите количество пассажиров: "))
passengers = []

for _ in range(n):
    a, b = map(int, input("  Введите станцию посадки и высадки: ").split())
    passengers.append((a, b))

t = int(input("Введите номер станции: "))
count = 0115 

for a, b in passengers:
    if a <= t <= b:
        count += 1

print(count)