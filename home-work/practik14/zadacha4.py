import random

rows, cols = 4, 5
matrix = [[random.randint(1, 10) for _ in range(cols)] for _ in range(rows)]

for row in matrix:
    print(row)

target = int(input("Введите значение для поиска: "))
positions = []

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] == target:
            positions.append((i, j))

if positions:
    print(f"Элемент {target} найден на позициях (строка, столбец): {positions}")
else:
    print(f"Элемент {target} не найден во вложенном списке.")
