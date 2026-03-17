line = input("Массив (числа через пробел): ")
arr = [int(x) for x in line.split()]

target = int(input("Искомое число: "))

found = False
position = -1

for i in range(len(arr)):
    if arr[i] == target:
        found = True
        position = i
        break

if found:
    print(f"Элемент найден на позиции: {position}")
else:
    print("Элемент отсутствует")
