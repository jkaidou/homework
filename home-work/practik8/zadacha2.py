all_even = True

for i in range(10):
    current_number = int(input())
    if current_number % 2 != 0:
        all_even = False

if all_even:
    print("YES")
else:
    print("NO")
