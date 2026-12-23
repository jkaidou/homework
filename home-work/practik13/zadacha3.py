file_path = input("Введите полный путь к файлу в Windows: ")
parts = file_path.split("\\")

for part in parts:
    print(part)
