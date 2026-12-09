
scores = [45, 88, 67, 90, 82]
highest = scores[0]
second = scores[0]
for score in scores:
    if score > highest:
        second = highest
        highest = score
    elif score > second and score != highest:
        second = score
print("Scores:", scores)
print("Highest score       =", highest)
print("Second highest score =", second)