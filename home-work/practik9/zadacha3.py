service_price = int(input("Введите цену за услугу ведьмака: "))
coins_count = 0

while service_price > 0:
    if service_price >= 25:
        coins_count += service_price // 25
        service_price %= 25
    elif service_price >= 10:
        coins_count += service_price // 10
        service_price %= 10
    elif service_price >= 5:
        coins_count += service_price // 5
        service_price %= 5
    else:
        coins_count += service_price
        service_price = 0

print(f"{coins_count}")
