import random

secret_number = random.randint(1, 10)
is_guessed = False

print("Я загадал число от 1 до 10. Попробуйте угадать его за 3 попытки!")

for attempt in range(1, 4):
    guess = int(input(f"Попытка {attempt}. Введите число от 1 до 10: "))
    if guess == secret_number:
        print("Угадали!")
        is_guessed = True
        break
    elif guess < secret_number:
        print("Неверно! Загаданное число больше.")
    else:
        print("Неверно! Загаданное число меньше.")

if not is_guessed:
    print(f"Попытки закончились. Было загадано число {secret_number}.")
