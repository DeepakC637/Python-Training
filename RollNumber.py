roll_numbers = [101, 105, 102, 108, 103]
search = int(input("Enter roll number to search: "))
found = False
for i in range(len(roll_numbers)):
    if roll_numbers[i] == search:
        print("Found at position:", i)
        found = True
        break
if not found:
    print("Not found")