with open('products.csv', 'r') as f:
    lines = f.readlines()

adult = 0.0
pensioner = 0.0
child = 0.0

for line in lines[1:]:
    data = line.strip().split(',')
    category = data[1]
    price = float(data[2])
    
    if category == 'взрослый':
        adult += price
    elif category == 'пенсионер':
        pensioner += price
    elif category == 'ребёнок':
        child += price

print(f"{adult:.2f} {pensioner:.2f} {child:.2f}")