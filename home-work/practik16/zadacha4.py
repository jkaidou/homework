cia = set(input("Введите агентов ЦРУ: ").split())
mi6 = set(input("Введите агентов МИ-6: ").split())
kgb = set(input("Введите агентов КГБ: ").split())

double_agents = sorted((cia & mi6) - kgb, reverse=True)
print(" ".join(double_agents))
