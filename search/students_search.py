n = int(input())

students = []
for _ in range(n):
    record = input().strip()
    students.append(record)

search_line = input().strip()
if search_line.lower().startswith("поиск:"):
    surname = search_line[6:].strip()
else:
    surname = search_line

found_list = []
for record in students:
    parts = record.split()
    if parts and parts[0] == surname:
        found_list.append(record)

if found_list:
    for record in found_list:
        print("Найден студент:")
        print(record)
else:
    print("Запись отсутствует")
