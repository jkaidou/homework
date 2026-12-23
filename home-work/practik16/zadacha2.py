allowed = set(input("Введите базу разрешенных ID: ").split())
incoming = input("Введите входящие ID: ").split()

for user_id in incoming:
    if user_id in allowed:
        print("OK")
    else:
        print("ADDED")
        allowed.add(user_id)
