n, m = map(int, input("Введите вместимость корабля и количество предметов: ").split())
items = []

for _ in range(m):
    name, weight, cost = input("  Введите название вес стоимость: ").split()
    weight = int(weight)
    cost = int(cost)
    items.append((name, weight, cost, cost / weight))

items.sort(key=lambda x: x[3], reverse=True)

capacity = n
result = []

for name, weight, cost, ratio in items:
    if capacity >= weight:
        result.append((name, weight, cost))
        capacity -= weight
    else:
        if capacity > 0:
            part = capacity / weight
            result.append((name, capacity, cost * part))
        break

for name, weight, cost in result:
    print(f"{name} {weight:.2f} {cost:.2f}")