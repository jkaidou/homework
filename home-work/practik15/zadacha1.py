labyrinth = input("Введите строку лабиринта из 25 символов: ").strip()

print("Лабиринт 5x5:")
for row_idx in range(5):
    start = row_idx * 5
    print(labyrinth[start:start + 5])

start_pos = labyrinth.find("н")
start_row, start_col = start_pos // 5, start_pos % 5
print(f"Вход ('н'): строка {start_row}, столбец {start_col}")

exit_pos = labyrinth.find("ф")
exit_row, exit_col = exit_pos // 5, exit_pos % 5
print(f"Выход ('ф'): строка {exit_row}, столбец {exit_col}")

distance = abs(start_row - exit_row) + abs(start_col - exit_col)
print(f"Расстояние между входом и выходом: {distance} шагов")

coins_count = labyrinth.count("м")
print(f"Монеты: {'🟡' * coins_count} (🟡x{coins_count})")

traps_count = labyrinth.count("л")
enemies_count = labyrinth.count("з")
total_damage = traps_count * 10 + enemies_count * 50
remaining_hp = max(0, 100 - total_damage)

full_hearts = remaining_hp // 10
empty_hearts = 10 - full_hearts
print(f"Здоровье: {'♥' * full_hearts}{'♡' * empty_hearts} ({remaining_hp} HP)")

emoji_labyrinth = (
    labyrinth.replace("0", "⬜")
    .replace("1", "⬛")
    .replace("л", "🔷")
    .replace("м", "🟡")
    .replace("ф", "🟫")
    .replace("з", "🐷")
    .replace("н", "⭐")
)

print("Лабиринт с эмодзи:")
for row_idx in range(5):
    start = row_idx * 5
    print(emoji_labyrinth[start:start + 5])
