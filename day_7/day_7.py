import regex
from typing import Optional


class Instruction:
    output: str
    requirements: list[str] = []
    
    coords: Optional[tuple[int, int]] = None

    def __init__(self, output: str, requirements: list[str]) -> None:
        self.output = output
        self.requirements = requirements

    def solve(self, all_known: dict[str, Instruction]) -> bool:
        return all(all_known.get(requirement, missingInstruction).coords for requirement in self.requirements)

class CoordInstruction(Instruction):
    def __init__(self, output: str, coords: tuple[int, int]) -> None:
        super().__init__(output, [])
        self.coords = coords

class RelativeInstruction(Instruction):
    offset: tuple[int, int]

    def __init__(self, output: str, requirements: list[str], offset: tuple[int, int]) -> None:
        super().__init__(output, requirements)
        self.offset = offset

    def solve(self, all_known: dict[str, Instruction]) -> bool:
        start = all_known.get(self.requirements[0], missingInstruction).coords
        if not start:
            return False

        self.coords = start[0] + self.offset[0], start[1] + self.offset[1]

        return True

class BetweenInstruction(Instruction):
    def solve(self, all_known: dict[str, Instruction]) -> bool:
        if not super().solve(all_known):
            return False

        x1, y1 = all_known[self.requirements[0]].coords
        x2, y2 = all_known[self.requirements[1]].coords
        
        x = x1 + round((x2 - x1) / 2)
        y = y1 + round((y2 - y1) / 2)

        self.coords = (x, y)

missingInstruction = Instruction("", [])

instructions: dict[str, Instruction] = {}

with open("day_7.txt", "r") as f:
    for line in f.readlines():
        line = line.rstrip()
        output, command = line.split(" is ")
        if "at" in command:
            positionFinder = regex.match(r"at (\d+),(\d+)", command)
            if not positionFinder:
                print(command)
                continue
            positon = int(positionFinder.group(1)), int(positionFinder.group(2))
            instructions[output] = CoordInstruction(output, positon)
        elif "from" in command:
            offsetFinder = regex.match(r"([+-]\d+),([+-]\d+) from (\w+)", command)
            if not offsetFinder:
                print(command)
                continue
            offset = int(offsetFinder.group(1)), int(offsetFinder.group(2))
            requires = [offsetFinder.group(3)]
            instructions[output] = RelativeInstruction(output, requires, offset)
        elif "between" in command:
            betweenFinder = regex.match(r"between (\w+) and (\w+)", command)
            if not betweenFinder:
                print(command)
                continue
            requires = [betweenFinder.group(1), betweenFinder.group(2)]
            instructions[output] = BetweenInstruction(output, requires)
        else:
            print(command)

while not instructions["SHOVEL"].coords:
    for instruction in instructions.values():
        instruction.solve(instructions)

print(instructions["SHOVEL"].coords)
