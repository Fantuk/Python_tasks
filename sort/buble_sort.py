arr = [5, 1, 4, 2, 8]
n = len(arr)
comparisons = 0
swaps = 0

print("Исходный массив:", arr)

for i in range(n):
    for j in range(0, n - i - 1):
        comparisons += 1
        if arr[j] > arr[j + 1]:
            temp = arr[j]
            arr[j] = arr[j + 1]
            arr[j + 1] = temp
            swaps += 1

print("Отсортированный массив:", arr)
print("Количество сравнений:", comparisons)
print("Количество обменов:", swaps)