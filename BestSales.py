sales = [5, 8, 2, 9, 4, 7]
best = sales[0] + sales[1] + sales[2]
for i in range(1, len(sales) - 2):
    total = sales[i] + sales[i + 1] + sales[i + 2]
    if total > best:
        best = total
print(best)