prices = [2, 7, 11, 15]
target = 9
seen = {}
for i, p in enumerate(prices):
    need = target - p
    if need in seen:
        print([seen[need], i])  
        break
    seen[p] = i