size: int = 141

treeMap: list[list[bool]] = [[False for _ in range(size)] for _ in range(size)]

with open("day_3.txt", "r") as f:
    for row in range(size):
        for column, char in enumerate(f.readline().rstrip("\n")):
            treeMap[row][column] = char == "#"

def search_squares(row: int, column: int) -> int:
    possibleMatches: list[tuple[int, int]] = [] # This is in steps from `column`
    for y in range(row, size):
        for x in range(column + 1, size):
            if treeMap[y][x]:
                possibleMatches.append((x - column, y - row))
    
    matches: int = 0
    for potential in possibleMatches:
        if row + potential[0] > size - 1 or row + sum(potential) > size - 1:
            continue
        if potential[1] > column or potential[1] > column + potential[0]:
            continue
        if treeMap[row + potential[0]][column - potential[1]] and treeMap[row + sum(potential)][column + potential[0] - potential[1]]:
            matches += 1
    return matches

squares: int = 0

for rowIdx, row in enumerate(treeMap):
    squares += sum(search_squares(rowIdx, columnIdx) for columnIdx, column in enumerate(row) if column)

print(squares)
