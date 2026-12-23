powers = [i ** 5 for i in range(151)]
powers_set = set(powers)
found = False

for a in range(1, 151):
    for b in range(a, 151):
        for c in range(b, 151):
            for d in range(c, 151):
                total_power = powers[a] + powers[b] + powers[c] + powers[d]
                if total_power in powers_set:
                    e = powers.index(total_power)
                    print(f"a = {a}, b = {b}, c = {c}, d = {d}, e = {e}")
                    print(f"Сумма: {a + b + c + d + e}")
                    found = True
                    break
            if found:
                break
        if found:
            break
    if found:
        break
