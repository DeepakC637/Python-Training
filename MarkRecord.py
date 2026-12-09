n = int(input("Enter the number of marks:"))
marks = []
for i in range(n):
    marks.append(int(input("Enter the mark:")))
print("First Mark:",max(marks))
print("Last Mark:",min(marks))
print("Number of marks:",len(marks))