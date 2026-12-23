CORRECT_PIN = 4590

while True:
    entered_pin = int(input("Введите пин-код: "))
    if entered_pin == CORRECT_PIN:
        print("Доступ разрешен")
        break
    else:
        print("Ошибка. Попробуйте еще раз")
