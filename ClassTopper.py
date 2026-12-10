marks = [[80, 70, 90], [60, 75, 65], [88, 92, 85]]
best_i = 0
best_total = sum(marks[0])
for i in range(1, len(marks)):
    total = sum(marks[i])
    if total > best_total:
        best_total = total
        best_i = i
print(best_i + 1, best_total) 