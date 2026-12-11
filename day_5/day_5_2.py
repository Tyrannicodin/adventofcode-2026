import sys
from typing import Any
from regex._main import Match
from itertools import permutations, product
import regex
from math import floor
from typing import Callable, Optional

sys.setrecursionlimit(9999)

buttonCaller = Callable[[int, int, int], int]
buttonMethod = tuple[buttonCaller, int, int]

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

buttonMethods:list[buttonMethod] = []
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

def cascading(current: int, buttonMethod: buttonMethod) -> None:
    method, arg1, arg2 = buttonMethod

    next = method(current, arg1, arg2)
    if next in targets or len(str(next)) > 4:
        return
    targets.add(next)

    for method in buttonMethods:
        cascading(current = next, buttonMethod = method)

for method in buttonMethods:
    cascading(0, method)

print(sum(targets))
