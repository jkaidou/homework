my_list = [1, 2, 3]
print("Исходный список:", my_list)
my_list[0] = 100
print("Изменённый список:", my_list)

my_tuple = (1, 2, 3)
print("Исходный кортеж:", my_tuple)
try:
    my_tuple[0] = 100
except TypeError as error:
    print("Ошибка при изменении кортежа:", error)

my_string = "cat"
print("Исходная строка:", my_string)
try:
    my_string[0] = 'b'
except TypeError as error:
    print("Ошибка при изменении строки:", error)

new_string = "b" + my_string[1:]
print("Новая строка:", new_string)
