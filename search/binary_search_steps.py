line = input("Массив (отсортированный, числа через пробел): ")
arr = [int(x) for x in line.split()]

target = int(input("Искомое число: "))

left = 0
right = len(arr) - 1
steps = 0
found = False

while left <= right:
    steps += 1
    mid = (left + right) // 2

    if arr[mid] == target:
        found = True
        break
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1

if found:
    print("Элемент найден.")
    print(f"Количество шагов: {steps}")
else:
    print("Элемент отсутствует.")
    print(f"Количество шагов: {steps}")
