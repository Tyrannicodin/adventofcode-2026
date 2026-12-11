order: dict[str, int] = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

steps: int = 0
current: int = 0
with open("day_2.txt", "r") as f:
    for strIdx in f.read():
        idx: int = order[strIdx]
        if idx > current:
            steps += idx - current
        else:
            steps += 6 - (current - idx)
        current = idx

print(steps)
