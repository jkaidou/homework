import random

rows, cols = 4, 5
matrix = [[random.randint(1, 50) for _ in range(cols)] for _ in range(rows)]

for row in matrix:
    print(row)

total_sum = 0
max_row_sum = sum(matrix[0])
max_row_index = 0

for i in range(len(matrix)):
    row_sum = 0
    for j in range(len(matrix[i])):
        row_sum += matrix[i][j]
    total_sum += row_sum
    print(f"Сумма строки {i}: {row_sum}")
    if row_sum > max_row_sum:
        max_row_sum = row_sum
        max_row_index = i

print(f"Общая сумма всех элементов: {total_sum}")
print(f"Строка с максимальной суммой: {max_row_index} (сумма = {max_row_sum})")
