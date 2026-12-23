lines_count = int(input("Введите количество строк: "))
all_chars = []

for _ in range(lines_count):
    line = input()
    all_chars.extend(list(line))

print(all_chars)
