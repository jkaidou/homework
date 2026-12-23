first_number = int(input("Введите первое число: "))

while True:
    second_number = int(input("Введите второе число: "))
    if second_number <= first_number:
        print("Ошибка. Второе число должно быть строго больше первого.")
    else:
        break

while True:
    third_number = int(input("Введите третье число: "))
    if third_number <= second_number:
        print("Ошибка. Третье число должно быть строго больше второго.")
    else:
        break

print("Последовательность принята")
