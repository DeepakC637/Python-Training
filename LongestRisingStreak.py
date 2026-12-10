temps = [1, 2, 3, 2, 3, 4, 5, 1]
best = 1
current = 1
for i in range(1, len(temps)):
    if temps[i] > temps[i - 1]:
        current += 1
        if current > best:
            best = current
    else:
        current = 1
print(best) 