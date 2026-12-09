temperatures = [31, 29, 34, 36, 30]
lowest = temperatures[0]        
for temp in temperatures:
    if temp < lowest:
        lowest = temp
print("Temperatures:", temperatures)
print("Lowest temperature =", lowest)