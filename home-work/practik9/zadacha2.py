people_between = 0
is_counting = False

while True:
    participant_name = input().strip()
    if participant_name == "Александра":
        is_counting = True
    elif participant_name == "Левон":
        break
    elif is_counting:
        people_between += 1

print(f"{people_between}")
