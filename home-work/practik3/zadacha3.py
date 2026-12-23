try:
    raw_num1 = input("Введите первое целое число: ")
    raw_num2 = input("Введите второе целое число: ")

    num1 = int(raw_num1)
    num2 = int(raw_num2)

    result = num1 + num2
    print(f"Сумма чисел {num1} и {num2} равна: {result}")

except ValueError:
    print("Ошибка ввода! Пожалуйста, вводите только целые числа (например, 5 или 10).")
