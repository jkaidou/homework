n = int(input("Введите натуральное число n: "))
alternating_sum = 0

for i in range(1, n + 1):
    if i % 2 != 0:
        alternating_sum += i
    else:
        alternating_sum -= i

print(alternating_sum)
