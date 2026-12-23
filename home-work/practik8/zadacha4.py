start_population = float(input("Введите стартовое количество организмов (m): "))
daily_increase_percent = float(input("Введите среднесуточное увеличение в % (p): "))
days_count = int(input("Введите количество дней (n): "))

current_population = start_population
growth_factor = 1 + daily_increase_percent / 100

for day in range(1, days_count + 1):
    print(f"{day} {current_population}")
    current_population *= growth_factor
