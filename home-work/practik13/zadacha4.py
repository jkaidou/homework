ip_address = input("Введите IP-адрес: ")
octets = ip_address.split(".")

if len(octets) == 4 and all(part.isdigit() and 0 <= int(part) <= 255 for part in octets):
    print("ДА")
else:
    print("НЕТ")
