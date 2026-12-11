from typing import Literal
from regex._main import Match
import regex

pattern = r"acc = (acc|-?\d+) (\+|-) (acc|-?\d+)($| if acc (>|<) (-?\d+))"


def string_to_number(string: str, acc: int) -> int:
    if string == "acc":
        return acc
    return int(string)

def handle_command(command: str, current: int) -> int:
    result: Match[str] | None = regex.match(pattern, command)
    if not result:
        raise ValueError("Unkown command structure", command)
    conditional = result.group(6)
    if conditional:
        if result.group(5) == ">" and current < int(result.group(6)):
            return current
        elif result.group(5) == "<" and current > int(result.group(6)):
            return current
    
    mult: Literal[-1, 1] = -1 if result.group(2) == "-" else 1

    return string_to_number(result.group(1), current) + string_to_number(result.group(3), current) * mult


inp = 2026

with open("day_11.txt", "r") as f:
    for line in f.readlines():
        inp = handle_command(line.rstrip(), inp)

print(inp)
