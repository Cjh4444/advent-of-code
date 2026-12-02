from collections import Counter

data = []
with open("data.txt") as f:
    data = [int(line) for line in f]

counts = dict(Counter(data))

top_3 = sorted(counts, key=counts.get, reverse=False)[:3]
print(top_3[0] * top_3[1] * top_3[2])


