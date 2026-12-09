sales = [1200, 850, 920, 1500, 700]
total = 0
for amount in sales:
    total = total + amount
average = total / len(sales)
print("Sales list :", sales)
print("Total sales =", total)
print("Average sales =", average)