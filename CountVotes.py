votes = ['A', 'B', 'A', 'C', 'A', 'B']
count_A = 0
for vote in votes:
    if vote == 'A':
        count_A = count_A + 1
print("Votes:", votes)
print("Votes for A =", count_A)