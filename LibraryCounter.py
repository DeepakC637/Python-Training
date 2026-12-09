pages = input("Enter page counts separated by space: ").split()
pages = [int(p) for p in pages]
senior_books = []
for p in pages:
    if p > 300:
        senior_books.append(str(p))
print(" ".join(senior_books))