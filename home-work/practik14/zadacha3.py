import random

rows, cols = 4, 5
matrix = [[random.randint(-20, 20) for _ in range(cols)] for _ in range(rows)]

filtered_matrix = []
for i in range(len(matrix)):
    positive_row = []
    for j in range(len(matrix[i])):
        if matrix[i][j] > 0:
            positive_row.append(matrix[i][j])
    filtered_matrix.append(positive_row)

print(f"Исходный список: {matrix}")
print(f"Отфильтрованный список (> 0): {filtered_matrix}")
