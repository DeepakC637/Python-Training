readings = [12, -5, 8, -1, 20]
print("Original readings:", readings)
for i in range(len(readings)):
    if readings[i] < 0:
        readings[i] = 0
print("Corrected readings:", readings)