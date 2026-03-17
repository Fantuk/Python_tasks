capacity = int(input("Вместимость: "))
n = int(input("Количество предметов: "))

items = []
for i in range(n):
    line = input().split()
    w, v = int(line[0]), int(line[1])
    items.append((w, v, i + 1))

items_sorted = sorted(items, key=lambda x: x[1] / x[0] if x[0] > 0 else 0, reverse=True)

chosen = []
cur_weight = 0
total_value = 0

for w, v, idx in items_sorted:
    if cur_weight + w <= capacity:
        chosen.append(idx)
        cur_weight += w
        total_value += v

chosen.sort()
chosen_str = ", ".join(str(i) for i in chosen)
print(f"Выбраны предметы: {chosen_str}")
print(f"Итоговая ценность: {total_value}")
