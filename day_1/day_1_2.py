from typing import Counter

with open("day_1.txt") as f:
    counted: Counter[str] = Counter(f.read().split("\n"))

start =  1
for item, count in counted.most_common()[-3:]:
    start *= int(item)

print(start)
