s1 = input("Введите первое слово: ")
s2 = input("Введите второе слово: ")

if sorted(s1) == sorted(s2):
    print("YES")
else:
    print("NO")