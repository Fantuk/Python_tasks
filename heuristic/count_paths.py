cities_line = input("Введите города: ")
cities = cities_line.split()
city_to_idx = {c: i for i, c in enumerate(cities)}

print("Введите возможные пути в город (каждая строка: TO = FROM1 FROM2 ...; пустая строка — конец)")
graph = [[] for _ in cities]
while True:
    line = input().strip()
    if not line:
        break
    part = line.split("=", 1)
    to_city = part[0].strip().split()[0]
    from_part = part[1].strip() if len(part) > 1 else ""
    if to_city not in city_to_idx:
        continue
    to_idx = city_to_idx[to_city]
    for name in from_part.split():
        name = name.strip()
        if name and name in city_to_idx:
            from_idx = city_to_idx[name]
            graph[from_idx].append(to_idx)

start_name = input("Город начала (например A): ")
mid_name = input("Город, через который идти (например В): ")
end_name = input("Город конца (например И): ")

start = city_to_idx[start_name]
mid = city_to_idx[mid_name]
end = city_to_idx[end_name]


def count_paths(from_v, to_v, memo=None):
    if memo is None:
        memo = {}
    if from_v == to_v:
        return 1
    key = (from_v, to_v)
    if key in memo:
        return memo[key]
    total = 0
    for neighbor in graph[from_v]:
        total += count_paths(neighbor, to_v, memo)
    memo[key] = total
    return total


paths_to_mid = count_paths(start, mid)
paths_mid_to_end = count_paths(mid, end)
total_paths = paths_to_mid * paths_mid_to_end

print(f"Всего путей: {total_paths}")
