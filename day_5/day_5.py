from typing import Any
from regex._main import Match
from itertools import permutations, product
import regex
from math import floor
from typing import Callable, Optional

buttonCaller = Callable[[int, int, int], int]

processors: dict[str, buttonCaller] = {
    r"\[(\d+)]": lambda current, arg1, arg2: int(str(current) + str(arg1)),
    r"\[\*(\d+)]": lambda current, arg1, arg2: current * arg1,
    r"\[/(\d+)]": lambda current, arg1, arg2: floor(current / arg1),
    r"\[(\d+)->(\d+)]": lambda current, arg1, arg2: int(str(current).replace(str(arg1), str(arg2))),
    r"\[oct]": lambda current, arg1, arg2: int(oct(current)[2:]),
    r"\[bksp]": lambda current, arg1, arg2: int(str(current)[0:-1] if len(str(current)) > 1 else 0),
}

with open("day_5.txt", "r") as f:
    buttons: list[str] = f.read().split(" ")

buttonMethods:list[tuple[buttonCaller, int, int]] = []
for unknownButton in buttons:
    for key in processors.keys():
        found: Match[str] | None = regex.match(key, unknownButton)
        if not found:
            continue

        groups: tuple[str, ...] = found.groups()
        arg1: int = int(groups[0]) if len(groups) > 0 else 0
        arg2: int = int(groups[1]) if len(groups) > 1 else 0

        buttonMethods.append((processors[key], arg1, arg2))
        break
    else:
        print(f"Unknown button: {unknownButton}")

targets: set[int] = {0}

for order in list(product(buttonMethods, repeat=3)) + list(product(buttonMethods, repeat=2)) + list(product(buttonMethods, repeat=1)):
    current: int = 0
    for method, arg1, arg2 in order:
        current = method(current, arg1, arg2)
        targets.add(current)

targetList: list[int] = list(targets)
targetList.sort()
print(targetList)
print(sum(targets))
