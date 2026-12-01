with open("input.txt", "r", encoding="utf-8") as file:
    rows = [id.rstrip("\n") for id in file]
counts = {}
for id in rows:
    counts[id] = counts.get(id, 0) + 1
sorted_counts = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))
print(sorted_counts)