table = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n = len(table)
main = 0
other = 0
for i in range(n):
    main += table[i][i]
    other += table[i][n - 1 - i]
print(main, other)   