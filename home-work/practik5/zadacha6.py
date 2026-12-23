import math


def calculate_distance(x1, y1, x2, y2):
    """
    Вычисляет евклидово расстояние между двумя точками на плоскости.

    Args:
        x1 (float): Координата X первой точки.
        y1 (float): Координата Y первой точки.
        x2 (float): Координата X второй точки.
        y2 (float): Координата Y второй точки.

    Returns:
        float: Расстояние между двумя точками.
    """
    return math.hypot(x2 - x1, y2 - y1)


def calculate_triangle_area(side_a, side_b, side_c):
    """
    Вычисляет площадь треугольника по длинам трех сторон по формуле Герона.

    Args:
        side_a (float): Длина первой стороны.
        side_b (float): Длина второй стороны.
        side_c (float): Длина третьей стороны.

    Returns:
        float: Площадь треугольника.
    """
    semi_perimeter = (side_a + side_b + side_c) / 2
    return math.sqrt(
        semi_perimeter
        * (semi_perimeter - side_a)
        * (semi_perimeter - side_b)
        * (semi_perimeter - side_c)
    )


x_a, y_a = map(float, input("Введите координаты точки A (x y) через пробел: ").split())
x_b, y_b = map(float, input("Введите координаты точки B (x y) через пробел: ").split())
x_c, y_c = map(float, input("Введите координаты точки C (x y) через пробел: ").split())

side_ab = calculate_distance(x_a, y_a, x_b, y_b)
side_bc = calculate_distance(x_b, y_b, x_c, y_c)
side_ca = calculate_distance(x_c, y_c, x_a, y_a)

triangle_area = calculate_triangle_area(side_ab, side_bc, side_ca)

print(f"Площадь треугольника: {triangle_area:.2f}")
