with open("input.txt") as f:
    ids = [int(line) for line in f if line.strip()]
    
counts = {}
for element in ids:
    if element in counts:
        counts[element] += 1
    else:
        counts[element] = 1

top = sorted(counts, key=counts.get, reverse=True)

a, b, c = top[:3]
print(a, b, c)
print(a * b * c)