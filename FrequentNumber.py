votes = [3, 1, 3, 2, 1, 3, 2]
counts = {}
for v in votes:
    counts[v] = counts.get(v, 0) + 1
number = max(counts, key=counts.get)
print(number, counts[number]) 