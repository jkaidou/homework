def selection_sort_while(items):
    """
    Сортирует список по возрастанию методом выбора с использованием цикла while.
    """
    sorted_list = items.copy()
    n = len(sorted_list)
    i = 0

    while i < n - 1:
        min_index = i
        j = i + 1
        while j < n:
            if sorted_list[j] < sorted_list[min_index]:
                min_index = j
            j += 1
        sorted_list[i], sorted_list[min_index] = sorted_list[min_index], sorted_list[i]
        i += 1

    return sorted_list


sample_data = [29, 10, 14, 37, 13]
print(f"Исходный список: {sample_data}")
print(f"Отсортированный список (Selection Sort): {selection_sort_while(sample_data)}")
