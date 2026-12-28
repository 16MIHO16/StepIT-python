items = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]

unique = []

for item in items:
    if item not in unique:
        unique.append(item)

print(unique)
