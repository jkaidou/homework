weight_kg, height_m = map(float, input("Введите вес (кг) и рост (м) через пробел: ").split())

bmi = weight_kg / (height_m ** 2)

print(f"Ваш Индекс Массы Тела (ИМТ): {bmi:.1f}")
