plants_raw = input("Введите растения на ферме (через запятую и пробел): ").strip()
plants_list = plants_raw.split(", ")

print("Растения на ферме:")
for plant in plants_list:
    print(plant)

hybrids_raw = input("Введите список возможных гибридов: ").strip()
parent1_cross, parent2_cross = input("Введите два названия растений для скрещивания (через пробел): ").strip().split()

hybrid_found = None
for recipe in hybrids_raw.split(";"):
    recipe = recipe.strip()
    if not recipe:
        continue
    parents_part, result_name = recipe.split("=")
    p1, p2 = parents_part.split("+")
    if (p1 == parent1_cross and p2 == parent2_cross) or (p1 == parent2_cross and p2 == parent1_cross):
        hybrid_found = result_name
        break

if hybrid_found:
    print(f"Получен гибрид: {hybrid_found}")
else:
    print("Эти растения нельзя скрестить")

name1 = input("Введите название 1-го родителя: ").strip()
color1, size1, growth1 = input("Введите цвет, размер и рост 1-го родителя (через пробел): ").strip().lower().split()

name2 = input("Введите название 2-го родителя: ").strip()
color2, size2, growth2 = input("Введите цвет, размер и рост 2-го родителя (через пробел): ").strip().lower().split()

if name1 <= name2:
    hybrid_color = color1
else:
    hybrid_color = color2

size_order = {"малый": 1, "средний": 2, "крупный": 3}
if size1 == size2:
    hybrid_size = size1
elif size_order[size1] < size_order[size2]:
    hybrid_size = f"{size1}/{size2}"
else:
    hybrid_size = f"{size2}/{size1}"

growth_order = {"медленный": 1, "средний": 2, "быстрый": 3}
if growth_order[growth1] <= growth_order[growth2]:
    hybrid_growth = growth1
else:
    hybrid_growth = growth2

print(f"Характеристики гибрида -> Цвет: {hybrid_color}, Размер: {hybrid_size}, Рост: {hybrid_growth}")
