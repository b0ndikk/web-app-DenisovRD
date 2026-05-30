n = int(input("Введите размер матрицы n: "))

A = []
B = []

for _ in range(n):
    A.append(list(map(int, input("  Строка матрицы A: ").split())))

for _ in range(n):
    B.append(list(map(int, input("  Строка матрицы B: ").split())))

result = [[0 for _ in range(n)] for _ in range(n)]

for i in range(n):
    for j in range(n):
        for k in range(n):
            result[i][j] += A[i][k] * B[k][j]

for row in result:
    print(' '.join(map(str, row)))