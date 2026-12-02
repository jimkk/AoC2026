# 10:33AM
from pathlib import Path
import math

def get_input(test_file = False) -> str:
    current_dir = Path(__file__).resolve().parent
    with open(f'{current_dir}/{"test_" if test_file else ""}input.txt', 'r', encoding="UTF-8") as f:
        return f.read()


pattern = 'roygbv'

program = get_input()

loc = 1
remainder = 0
total_travel = 0

for c in program:
    if c in pattern[loc:]:
        # print(f"found {c} in {pattern[loc:]}")
        pass
    else:
        remainder = len(pattern) - loc
        # print(f'reset loop {pattern[loc:] + pattern} (remainder: {remainder})')
        loc = 0
    new_loc = pattern[loc:].find(c) + 1
    total_travel += new_loc + remainder
    loc += new_loc
    remainder = 0

print('Part 1:', total_travel) # 10:59AM

# ---------- Part 2 ----------
instruction_counts = {x:program.count(x) for x in pattern}

def waypoint_ranked(current: str) -> list[str]:
    current_pos = pattern.find(current)
    return [current] + [*reversed(pattern[:current_pos])] + [*reversed(pattern[current_pos + 1:])]

current_waypoint = pattern[0]
total_travel = 0
while(sum([instruction_counts[x] for x in instruction_counts])):
    for i, w in enumerate(waypoint_ranked(current_waypoint)):
        if instruction_counts[w] > 0:
            total_travel += len(pattern) - i
            instruction_counts[w] -= 1
            current_waypoint = w
            break
print('Part 2:', total_travel) # 11:23AM
