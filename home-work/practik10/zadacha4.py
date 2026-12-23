total_sum = 0

while True:
    item_price = int(input("Введите цену товара (0 для завершения): "))
    if item_price == 0:
        break
    elif item_price < 0:
        print("Ошибка цены")
        continue
    else:
        total_sum += item_price

if total_sum > 1000:
    final_sum = total_sum * 0.9
    print(f"Итоговая сумма к оплате со скидкой 10%: {final_sum:.2f} руб.")
else:
    print(f"Итоговая сумма к оплате: {total_sum} руб.")
