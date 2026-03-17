arr = [1, 2, 3, 4, 5]
n = len(arr)
passes = 0

for i in range(n):
    swapped = False
    passes += 1
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            temp = arr[j]
            arr[j] = arr[j + 1]
            arr[j + 1] = temp
            swapped = True
    if swapped == False:
        break

if passes == 1:
    print("Массив уже отсортирован.")
print("Количество проходов:", passes)