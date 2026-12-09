n = int(input("How many marks do you want to enter? "))
marks = []
for i in range(n):
    mark = float(input(f"Enter mark {i + 1}: "))
    marks.append(mark)
print("\nMarks list:", marks)