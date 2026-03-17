line = input("Массив (числа через пробел): ")
arr = [int(x) for x in line.split()]

target = int(input("Искомое число: "))

positions = []

for i in range(len(arr)):
    if arr[i] == target:
        positions.append(i)

if positions:
    result = " ".join(str(p) for p in positions)
    print(f"Элемент найден на позициях: {result}")
else:
    print("Элемент отсутствует")
