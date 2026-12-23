agent = (2, 2)
points = {(1, 1), (5, 5), (0, 3)}

closest_point = min(points, key=lambda p: abs(p[0] - agent[0]) + abs(p[1] - agent[1]))
min_distance = abs(closest_point[0] - agent[0]) + abs(closest_point[1] - agent[1])

print(f"Ближайшая точка эвакуации: {closest_point}, расстояние: {min_distance}")
