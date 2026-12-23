n = int(input("Введите натуральное число n: "))
current_number = 0

while current_number < n:
    current_number += 1
    if 5 <= current_number <= 9 or 17 <= current_number <= 37 or 78 <= current_number <= 87:
        continue
    print(f"{current_number}")
