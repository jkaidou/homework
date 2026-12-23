prices = [int(x) for x in input("Введите цены предметов через пробел: ").split()]

ascending_prices = sorted(prices)
descending_prices = sorted(prices, reverse=True)
original_order = prices.copy()
reverse_order = prices[::-1]

print(f"Сортировка по возрастанию: {ascending_prices}")
print(f"Сортировка по убыванию: {descending_prices}")
print(f"Оригинальный порядок (от старых к новым): {original_order}")
print(f"Обратный порядок (от новых к старым): {reverse_order}")
