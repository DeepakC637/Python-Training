days = [3000, 4500, 2000, 5000]
total = 0
cumulative = []
for steps in days:
    total += steps
    cumulative.append(total)
print(cumulative)  