count = int(input("Введите количество чисел n (n >= 2): "))

first_max = 0
second_max = 0

for i in range(count):
    number = int(input())
    if number > first_max:
        second_max = first_max
        first_max = number
    elif number > second_max:
        second_max = number

print(first_max)
print(second_max)
