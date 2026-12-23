NOMINAL_5000 = 5000
NOMINAL_2000 = 2000
NOMINAL_1000 = 1000
NOMINAL_500 = 500
NOMINAL_200 = 200
NOMINAL_100 = 100

amount = int(input("Введите сумму для снятия (кратную 100): "))
remaining = amount

count_5000 = remaining // NOMINAL_5000
remaining %= NOMINAL_5000

count_2000 = remaining // NOMINAL_2000
remaining %= NOMINAL_2000

count_1000 = remaining // NOMINAL_1000
remaining %= NOMINAL_1000

count_500 = remaining // NOMINAL_500
remaining %= NOMINAL_500

count_200 = remaining // NOMINAL_200
remaining %= NOMINAL_200

count_100 = remaining // NOMINAL_100

print(f"Отчет о выдаче суммы {amount} руб.:")
print(f"Купюр по {NOMINAL_5000} руб.: {count_5000} шт.")
print(f"Купюр по {NOMINAL_2000} руб.: {count_2000} шт.")
print(f"Купюр по {NOMINAL_1000} руб.: {count_1000} шт.")
print(f"Купюр по {NOMINAL_500} руб.: {count_500} шт.")
print(f"Купюр по {NOMINAL_200} руб.: {count_200} шт.")
print(f"Купюр по {NOMINAL_100} руб.: {count_100} шт.")
