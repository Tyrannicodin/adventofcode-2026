from typing import Counter

def sections_match(sections: list[str], expected_length: int) -> bool:
    #sections[0] = "?" * (expected_length - len(sections[0])) + sections[0]
    sections[-1] = sections[-1] + "?" * (expected_length - len(sections[-1]))
    
    comparator: str = "?" * expected_length
    for section in sections:
        for i, char in enumerate(section):
            if char != "?":
                comparator = comparator[:i] + char + comparator[i + 1:] 

    return all(
        all(char == compared or char == "?" for char, compared in zip(section, comparator))
        for section in sections
    )

def segment(code: str, length: int) -> list[str]:
    return [code[max(offset, 0):min(offset + length, len(code))] for offset in range(0, len(code), length)]

def get_shortest_pattern(start_length: int, code: str) -> int:
    length: int = start_length
    segments: list[str] = segment(code, length)
    while not sections_match(segments, length):
        length += 1
        segments = segment(code, length)
    
    return length

instructions = 0

with open("day_4.txt", "r") as f:
    for code in f.readlines():
        counted: Counter[str] = Counter(code.rstrip())
        min_len: int = len(counted) - (1 if "?" in  counted else 0)
        if min_len < 2:
            instructions += 1
            continue
        instructions += get_shortest_pattern(min_len, code.rstrip())

print(instructions)
