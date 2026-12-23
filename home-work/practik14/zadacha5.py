capacity = int(input("Введите вместимость рюкзака N: "))
loot_values = [int(x) for x in input("Введите ценности предметов через пробел: ").split()]

loot_values.sort(reverse=True)
max_total_value = 0

for item_value in loot_values[:capacity]:
    if item_value > 0:
        max_total_value += item_value

print(max_total_value)
