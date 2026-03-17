line = input("Массив (отсортированный, числа через пробел): ")
arr = [int(x) for x in line.split()]

target = int(input("Искомое число: "))

left = 0
right = len(arr) - 1
found = False
position = -1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        found = True
        position = mid
        break
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1

if found:
    print(f"Элемент найден на позиции: {position}")
else:
    print("Элемент отсутствует")
