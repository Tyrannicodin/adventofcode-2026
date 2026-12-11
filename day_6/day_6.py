import sys
from collections import defaultdict
from math import floor, sqrt
from typing import Optional


sys.setrecursionlimit(41**2)

connections: defaultdict[str, set[str]] = defaultdict(lambda: set())

with open("day_6.txt", "r") as f:
    for connector in f.readlines():
        fromConnector, connectionsTo = connector.rstrip().split("-")
        for toConnector in connectionsTo.split(","):
            connections[toConnector].add(fromConnector)
            connections[fromConnector].add(toConnector)

sizeTarget: float = sqrt(len(connections))
if sizeTarget != int(sizeTarget):
    print("Not square")
    exit()

size: int = int(sizeTarget)

lightMap: list[list[str]] = [["" for _ in range(size)] for _ in range(size)]

written: set[str]  = set() # Previous passes
writing: set[str] = set() # Current pass

def rotate_tuple_cw(to_rotate: tuple[int, int]) -> tuple[int, int]:
    new_tuple = (-to_rotate[1], to_rotate[0])
    return new_tuple

def draw_sides(initial: str, x: int, y: int, direction: tuple[int, int]) -> None:
    lightMap[y][x] = initial
    writing.add(initial)
    for connector in connections[initial]:
        if connector in written or connector in writing:
            continue
        if len([con for con in connections[connector] if con not in written]) == 3:
            draw_sides(connector, x + direction[0], y + direction[1], direction)
        elif len([con for con in connections[connector] if con not in written]) == 2:
            draw_sides(connector, x + direction[0], y + direction[1], rotate_tuple_cw(direction))

corner: Optional[str] = None
for connectorId, connectorConnections in connections.items():
    if len(connectorConnections) == 2:
        corner = connectorId
        break

if not corner:
    exit()

step = 0
while True:
    draw_sides(corner, step, step, (1, 0))

    if step == floor(size / 2):
        break

    close_edge_shares  = connections[lightMap[step][step + 1]].intersection(connections[lightMap[step + 1][step]])
    close_edge_shares.remove(corner)
    corner = close_edge_shares.pop()

    written.update(writing)
    for placed in writing:
        connections.pop(placed)
    writing = set()

    step += 1

print(lightMap[floor(size / 2)][floor(size / 2)])
