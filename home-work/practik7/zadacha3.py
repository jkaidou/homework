PRICE_COFFEE = 120
PRICE_TEA = 80
PRICE_JUICE = 100
PRICE_WATER = 50
PRICE_LEMONADE = 90

DISCOUNT_STUDENT = 0.20
DISCOUNT_VIP = 0.15


def get_portion_word(count):
    last_two = count % 100
    last_one = count % 10
    match last_two:
        case 11 | 12 | 13 | 14:
            return "порций"
        case _:
            match last_one:
                case 1:
                    return "порция"
                case 2 | 3 | 4:
                    return "порции"
                case _:
                    return "порций"


print("Меню кафе:")
print(f"1. Кофе ☕ — {PRICE_COFFEE} руб.")
print(f"2. Чай 🍵 — {PRICE_TEA} руб.")
print(f"3. Сок 🧃 — {PRICE_JUICE} руб.")
print(f"4. Вода 💧 — {PRICE_WATER} руб.")
print(f"5. Лимонад 🥤 — {PRICE_LEMONADE} руб.")

drink_choice = input("Выберите номер напитка (1-5) или введите его название: ").strip().lower()

drink_name = ""
drink_emoji = ""
unit_price = 0
is_valid_drink = True

match drink_choice:
    case "1" | "кофе":
        drink_name = "Кофе"
        drink_emoji = "☕"
        unit_price = PRICE_COFFEE
    case "2" | "чай":
        drink_name = "Чай"
        drink_emoji = "🍵"
        unit_price = PRICE_TEA
    case "3" | "сок":
        drink_name = "Сок"
        drink_emoji = "🧃"
        unit_price = PRICE_JUICE
    case "4" | "вода":
        drink_name = "Вода"
        drink_emoji = "💧"
        unit_price = PRICE_WATER
    case "5" | "лимонад":
        drink_name = "Лимонад"
        drink_emoji = "🥤"
        unit_price = PRICE_LEMONADE
    case _:
        is_valid_drink = False
        print(f"❌ Ошибка: напиток '{drink_choice}' не найден в меню.")

if is_valid_drink:
    portions_raw = input("Введите количество порций: ").strip()
    match portions_raw.isdigit():
        case True:
            portions = int(portions_raw)
            match portions > 0:
                case True:
                    promo_code = input(
                        "Введите промокод (STUDENT / VIP) или нажмите Enter, если кода нет: "
                    ).strip().upper()

                    subtotal = unit_price * portions
                    discount_rate = 0.0
                    discount_label = ""

                    match promo_code:
                        case "STUDENT":
                            discount_rate = DISCOUNT_STUDENT
                            discount_label = "STUDENT"
                        case "VIP":
                            discount_rate = DISCOUNT_VIP
                            discount_label = "VIP"
                        case "":
                            discount_rate = 0.0
                        case _:
                            print(f"⚠️ Промокод '{promo_code}' недействителен, скидка не применена.")

                    discount_amount = int(subtotal * discount_rate)
                    total_to_pay = subtotal - discount_amount
                    portion_word = get_portion_word(portions)

                    print()
                    print("╔══════════════════════════════════════════╗")
                    print(f"║           {drink_emoji} КВИТАНЦИЯ КАФЕ {drink_emoji}           ║")
                    print("╚══════════════════════════════════════════╝")
                    print(f"Товар: {drink_name} {drink_emoji}")
                    print(f"Цена за порцию: {unit_price} руб")
                    print(f"Количество: {portions} {portion_word}")
                    print(f"Сумма: {subtotal} руб")
                    if discount_amount > 0:
                        discount_percent = int(discount_rate * 100)
                        print(f'Скидка "{discount_label}" ({discount_percent}%): -{discount_amount} руб')
                    print("============================================")
                    print(f"💰 К ОПЛАТЕ: {total_to_pay} руб")
                    print("============================================")
                case False:
                    print("❌ Ошибка: количество порций должно быть больше нуля.")
        case False:
            print("❌ Ошибка: количество порций должно быть целым положительным числом.")
