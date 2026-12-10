table = [[1, 2, 3], [4, 5, 6]]
rows = len(table)
cols = len(table[0])
transposed = []
for j in range(cols):
    new_row = []
    for i in range(rows):
        new_row.append(table[i][j])
    transposed.append(new_row)
print(transposed) 