words = input("Введите строку слов через пробел: ").split()
unique_words = set(words)

print(f"Количество: {len(unique_words)}")
print(f"Слова: {' '.join(sorted(unique_words))}")
