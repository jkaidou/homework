dept1 = set(int(x) for x in input("Введите ID отдела 1: ").split())
dept2 = set(int(x) for x in input("Введите ID отдела 2: ").split())
dept3 = set(int(x) for x in input("Введите ID отдела 3: ").split())

all_staff = set(range(11))
present_staff = dept1 | dept2 | dept3
ghosts = sorted(all_staff - present_staff)

print(" ".join(str(x) for x in ghosts))
