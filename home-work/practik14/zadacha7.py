def bubble_sort_while(items):
    """
    Сортирует список по возрастанию методом пузырька с использованием цикла while и флага.
    """
    sorted_list = items.copy()
    n = len(sorted_list)
    swapped = True

    while swapped:
        swapped = False
        i = 0
        while i < n - 1:
            if sorted_list[i] > sorted_list[i + 1]:
                sorted_list[i], sorted_list[i + 1] = sorted_list[i + 1], sorted_list[i]
                swapped = True
            i += 1
        n -= 1

    return sorted_list


sample_data = [64, 34, 25, 12, 22, 11, 90]
print(f"Исходный список: {sample_data}")
print(f"Отсортированный список (Bubble Sort): {bubble_sort_while(sample_data)}")
