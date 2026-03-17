cities_line = input("Города (через пробел, например A B C D): ")
cities = cities_line.split()
n = len(cities)

matrix = []
for i in range(n):
    row = [int(x) for x in input().split()]
    matrix.append(row)

start_name = input("Начальный город: ")
start = cities.index(start_name)

visited = [False] * n
visited[start] = True
route = [cities[start]]
total_dist = 0
current = start

for _ in range(n - 1):
    best_j = -1
    best_d = float("inf")
    for j in range(n):
        if not visited[j] and matrix[current][j] > 0 and matrix[current][j] < best_d:
            best_d = matrix[current][j]
            best_j = j
    if best_j == -1:
        break
    visited[best_j] = True
    route.append(cities[best_j])
    total_dist += best_d
    current = best_j

path_str = " → ".join(route)
print("Кратчайший путь из чтобы посетить все точки:")
print(path_str)
print(f"Займёт этот путь: {total_dist}")
