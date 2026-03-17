n = int(input())

last_names = []
first_names = []
grades = []

for i in range(n):
    parts = input().split()
    last_names.append(parts[0])
    first_names.append(parts[1])
    grades.append(float(parts[2]))

for i in range(n):
    for j in range(0, n - i - 1):
        swap = False
        if grades[j] < grades[j + 1]:
            swap = True
        elif grades[j] == grades[j + 1]:
            if last_names[j] > last_names[j + 1]:
                swap = True
        if swap == True:
            temp = grades[j]
            grades[j] = grades[j + 1]
            grades[j + 1] = temp

            temp = last_names[j]
            last_names[j] = last_names[j + 1]
            last_names[j + 1] = temp

            temp = first_names[j]
            first_names[j] = first_names[j + 1]
            first_names[j + 1] = temp

print(n)
top = min(5, n)
for i in range(top):
    print(last_names[i], first_names[i], grades[i])