max_number = 0

while True:
    current_number = int(input("Введите натуральное число (0 для выхода): "))
    if current_number == 0:
        break
    elif current_number > max_number:
        max_number = current_number

print(f"Самое большое число: {max_number}")
