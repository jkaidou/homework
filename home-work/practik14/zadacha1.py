import random

rows, cols = 4, 5
matrix = [[random.randint(1, 99) for _ in range(cols)] for _ in range(rows)]

for row in matrix:
    print(row)

max_value = matrix[0][0]
max_row = 0
max_col = 0

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] > max_value:
            max_value = matrix[i][j]
            max_row = i
            max_col = j

print(f"Максимальный элемент: {max_value}, позиция: строка {max_row}, столбец {max_col}")
