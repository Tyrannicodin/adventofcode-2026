treeMap: list[list[bool]] = [[False for _ in range(141)] for _ in range(141)]

with open("day_3.txt", "r") as f:
    for row in range(141):
        for column, char in enumerate(f.readline().rstrip("\n")):
            treeMap[row][column] = char == "#"

def search_squares(row: int, column: int) -> int:
    headRow: list[bool] = treeMap[row]
    
    possibleMatches: list[int] = [] # This is in steps from `column`
    for possibleMatch in range(column + 1, 141):
        if headRow[possibleMatch]:
            possibleMatches.append(possibleMatch - column)
    
    matches: int = 0
    for potential in possibleMatches:
        if row + potential > 140:
            continue
        if treeMap[row + potential][column] and treeMap[row + potential][column + potential]:
            matches += 1

    return matches

squares: int = 0

for rowIdx, row in enumerate(treeMap):
    squares += sum(search_squares(rowIdx, columnIdx) for columnIdx, column in enumerate(row) if column)

print(squares)
