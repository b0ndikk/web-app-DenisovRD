import string

with open('example.txt', 'r') as f:
    text = f.read()

for p in string.punctuation:
    text = text.replace(p, ' ')

words = text.split()
max_len = 0
result = []

for word in words:
    if len(word) > max_len:
        max_len = len(word)
        result = [word]
    elif len(word) == max_len:
        result.append(word)

for word in result:
    print(word)