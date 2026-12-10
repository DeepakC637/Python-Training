rolls = [1, 2, 4, 5, 6]
n = 6
missing = n * (n + 1) // 2 - sum(rolls)
print(missing)  