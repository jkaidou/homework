FUEL_PRICE_PER_LITER = 49.5
DISTANCE_UNIT_KM = 100


def calculate_trip_expenses(distance_km, consumption_per_100km, fuel_price=FUEL_PRICE_PER_LITER):
    """
    Рассчитывает необходимый объем топлива и стоимость поездки на автомобиле.

    Args:
        distance_km (float): Расстояние поездки в километрах.
        consumption_per_100km (float): Расход топлива в литрах на 100 км.
        fuel_price (float): Стоимость одного литра топлива в рублях.

    Returns:
        tuple[float, float]: Кортеж из необходимого количества топлива (л) и общей стоимости (руб.).
    """
    fuel_needed = distance_km * (consumption_per_100km / DISTANCE_UNIT_KM)
    total_cost = fuel_needed * fuel_price
    return fuel_needed, total_cost


trip_distance, fuel_consumption = map(
    float,
    input("Введите расстояние (км) и расход топлива на 100 км (л) через пробел: ").split()
)

needed_liters, trip_cost = calculate_trip_expenses(trip_distance, fuel_consumption)

print(f"Необходимо топлива: {needed_liters:.2f} л")
print(f"Общая стоимость поездки: {trip_cost:.2f} руб.")
