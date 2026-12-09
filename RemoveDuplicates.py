rolls = [101, 105, 102, 105, 103, 101]
unique = []
for roll in rolls:
    if roll not in unique:
        unique.append(roll)
print("Original :", rolls)
print("Unique   :", unique)