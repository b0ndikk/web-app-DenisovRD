s = input("Введите слово заглавными буквами: ")
vowels = 'AEIOU'
kevin = 0
stuart = 0

for i in range(len(s)):
    if s[i] in vowels:
        kevin += len(s) - i
    else:
        stuart += len(s) - i

if kevin > stuart:
    print(f"Кевин {kevin}")
elif stuart > kevin:
    print(f"Стюарт {stuart}")
else:
    print("Ничья")