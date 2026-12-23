server_a = set(input("Введите файлы на Сервере A: ").split())
server_b = set(input("Введите файлы на Сервере B: ").split())

common_files = sorted(server_a & server_b)
lost_files = sorted(server_a - server_b)

print(f"Общие: {' '.join(common_files)}")
print(f"Потерянные: {' '.join(lost_files)}")
