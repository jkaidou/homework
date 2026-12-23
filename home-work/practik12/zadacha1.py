n = int(input("Введите натуральное число n: "))
odd_numbers = [num for num in range(1, n + 1, 2)]
print(f"Список нечётных чисел от 1 до {n}: {odd_numbers}")
