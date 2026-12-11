from collections import Counter
import regex
from typing import Optional

class MultiInstruction:
    def __init__(self, output: str) -> None:
        self.instructions: list[Instruction] = []
        self.coords: Optional[tuple[int, int]] = None
        self.output: str = output

    def add(self, instruction: Instruction) -> None:
        self.instructions.append(instruction)

    def solve(self, all_known: dict[str, Instruction], debug: bool = False) -> bool:
        if self.coords:
            return True

        solved = False
        possible_solutions = []
        for option in self.instructions:
            if option.solve(instructions):
                possible_solutions.append(option.coords)
                solved = True
        
        if len(possible_solutions) == 0:
            return False
        
        if all(possible_solutions[0] == solution for solution in possible_solutions):
            self.coords = possible_solutions[0]

        return solved

class Instruction:
    def __init__(self, output: str, requirements: list[str]) -> None:
        self.output: str = output
        self.requirements: list[str] = requirements
        self.coords: Optional[tuple[int, int]] = None

    def solve(self, all_known: dict[str, MultiInstruction]) -> bool:
        return all(all_known.get(requirement, missingInstruction).coords for requirement in self.requirements)

class CoordInstruction(Instruction):
    def __init__(self, output: str, coords: tuple[int, int]) -> None:
        super().__init__(output, [])
        self.coords = coords

class RelativeInstruction(Instruction):
    def __init__(self, output: str, requirements: list[str], offset: tuple[int, int]) -> None:
        super().__init__(output, requirements)
        self.offset: tuple[int, int] = offset

    def solve(self, all_known: dict[str, MultiInstruction]) -> bool:
        start = all_known.get(self.requirements[0], missingInstruction).coords
        if not start:
            return False

        self.coords = start[0] + self.offset[0], start[1] + self.offset[1]

        return True

class BetweenInstruction(Instruction):
    def solve(self, all_known: dict[str, MultiInstruction]) -> bool:
        if not super().solve(all_known):
            return False

        x1, y1 = all_known[self.requirements[0]].coords
        x2, y2 = all_known[self.requirements[1]].coords
        
        x = x1 + round((x2 - x1) / 2)
        y = y1 + round((y2 - y1) / 2)

        self.coords = (x, y)

        return True

class DoubleDistanceInstruction(Instruction):
    def __init__(self, output: str, start: str, to: str) -> None:
        super().__init__(output, [start, to])
        self.start: str = start
        self.to: str = to

    def solve(self, all_known: dict[str, MultiInstruction]) -> bool:
        if not super().solve(all_known):
            return False
        
        x1, y1 = all_known[self.start].coords
        x2, y2 = all_known[self.to].coords

        x = x1 + (x2 - x1) * 2
        y = y1 + (y2 - y1) * 2

        self.coords = (x, y)

        return True

missingInstruction = MultiInstruction("")

instructions: dict[str, MultiInstruction] = {}

def add_instruction(key: str, instruction: Instruction) -> None:
    if key not in instructions:
        instructions[key] = MultiInstruction(key)
    instructions[key].add(instruction)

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
            add_instruction(output, CoordInstruction(output, positon))
        elif "from" in command:
            offsetFinder = regex.match(r"([+-]\d+),([+-]\d+) from (\w+)", command)
            if not offsetFinder:
                print(command)
                continue
            offset = int(offsetFinder.group(1)), int(offsetFinder.group(2))
            requires = [offsetFinder.group(3)]
            add_instruction(output, RelativeInstruction(output, requires, offset))
            add_instruction(requires[0], RelativeInstruction(requires[0], [output], (-offset[0], -offset[1])))
        elif "between" in command:
            betweenFinder = regex.match(r"between (\w+) and (\w+)", command)
            if not betweenFinder:
                print(command)
                continue
            requires = [betweenFinder.group(1), betweenFinder.group(2)]
            add_instruction(output, BetweenInstruction(output, requires))
            add_instruction(requires[0], DoubleDistanceInstruction(requires, requires[1], output))
            add_instruction(requires[1], DoubleDistanceInstruction(requires, requires[0], output))
        else:
            print(command)

prevOrder = []
passes = 0
try:
    while not instructions["X"].coords:
        order = []
        for key in instructions.keys():
            order.append(instructions[key].solve(instructions))
        if sum(int(solved) for solved in prevOrder) == 290:
            print("All solved")
            print(sum(int(solved) for solved in order))
            print("No progress, quiting")
            break
        passes += 1
        prevOrder = order
except KeyboardInterrupt:
    pass

seen_target: set[str] = set()

def get_all_instructions(key: str) -> None:
    print(key)
    seen_target.add(key)
    for instruction in instructions[key].instructions:
        [get_all_instructions(requirement) for requirement in instruction.requirements if requirement not in seen_target]

get_all_instructions("X")

not_found: set[str] = set()

for item in seen_target:
    if instructions[item].coords:
        continue
    not_found.add(item)

for item in not_found:
    for individual in instructions[item].instructions:
        if set(individual.requirements).isdisjoint(not_found):
            print("All requirements of", item, "should be met")


print(sum(int(solved) for solved in prevOrder), "solved of", len(prevOrder), "in", passes, "passes.")

print(instructions["SHOVEL"].coords)
