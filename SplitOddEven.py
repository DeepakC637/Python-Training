numbers = [10, 15, 22, 7, 8, 9]
even = []
odd = []
for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
print("Original :", numbers)
print("Even     :", even)
print("Odd      :", odd)