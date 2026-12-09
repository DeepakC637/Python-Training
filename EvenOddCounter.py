numbers = input("Enter numbers separated by space: ").split()
numbers = [int(num) for num in numbers]
even_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
print(even_count)