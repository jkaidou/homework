log1 = set(input("Введите IP из лога 1: ").split())
log2 = set(input("Введите IP из лога 2: ").split())
log3 = set(input("Введите IP из лога 3: ").split())

all_ips = log1 | log2 | log3
everywhere_ips = log1 & log2 & log3
suspicious_ips = sorted(all_ips - everywhere_ips)

print(" ".join(suspicious_ips))
