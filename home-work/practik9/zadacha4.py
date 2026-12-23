number = int(input("Введите натуральное число: "))
last_digit = number % 10

count_threes = 0
count_last_digit = 0
count_even = 0
sum_greater_five = 0
product_greater_seven = 1
count_zero_five = 0

while number > 0:
    digit = number % 10

    if digit == 3:
        count_threes += 1
    if digit == last_digit:
        count_last_digit += 1
    if digit % 2 == 0:
        count_even += 1
    if digit > 5:
        sum_greater_five += digit
    if digit > 7:
        product_greater_seven *= digit
    if digit == 0 or digit == 5:
        count_zero_five += 1

    number //= 10

print(f"{count_threes}")
print(f"{count_last_digit}")
print(f"{count_even}")
print(f"{sum_greater_five}")
print(f"{product_greater_seven}")
print(f"{count_zero_five}")
