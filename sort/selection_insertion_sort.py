import time

arr = [9, 3, 7, 1, 6]
n = len(arr)

a = []
for x in arr:
    a.append(x)

start = time.perf_counter()

for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
        if a[j] < a[min_idx]:
            min_idx = j
    temp = a[i]
    a[i] = a[min_idx]
    a[min_idx] = temp

t1 = (time.perf_counter() - start) * 1000
print("Сортировка выбором:", a, f"(время: {t1:.4f} мс)")

b = []
for x in arr:
    b.append(x)

start = time.perf_counter()

for i in range(1, n):
    key = b[i]
    j = i - 1
    while j >= 0 and b[j] > key:
        b[j + 1] = b[j]
        j -= 1
    b[j + 1] = key

t2 = (time.perf_counter() - start) * 1000
print("Сортировка вставками:", b, f"(время: {t2:.4f} мс)")