n, m = map(int, input("Введите n (размер массива) и m (размер множеств): ").split())
arr = list(map(int, input("Введите элементы массива через пробел: ").split()))
A = set(map(int, input("Введите элементы множества A через пробел: ").split()))
B = set(map(int, input("Введите элементы множества B через пробел: ").split()))

happiness = 0

for num in arr:
    if num in A:
        happiness += 1
    elif num in B:
        happiness -= 1

print(happiness)