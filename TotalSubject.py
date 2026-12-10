marks = [[80, 70, 90], [60, 75, 65], [88, 92, 85]]
n_subjects = len(marks[0])
for j in range(n_subjects):
    total = 0
    for student in marks:
        total += student[j]
    print(j + 1, total)
