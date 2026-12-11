from typing import Counter


order: dict[str, int] = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

with open("day_2.txt", "r") as f:
    instructions: Counter[str] = Counter(f.read())

steps: int = 0
steps += instructions["r"] * 6
steps += (instructions["o"] - 1) * 6
steps += (instructions["y"] - 1) * 6
steps += (instructions["g"] - 1) * 6
steps += (instructions["b"] - 1) * 6
steps += (instructions["v"] - 1) * 6

steps += 25 # Transitions

print(steps)
