def print_arr(arr, i=0):
    if i >= len(arr):
        return
    print(arr[i], end=" " if i < len(arr) - 1 else "")
    print_arr(arr, i + 1)


line = input("Массив: ")
arr = [int(x) for x in line.split()]
print_arr(arr)
print()
