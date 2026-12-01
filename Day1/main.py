# Part 1 start: 11:14AM
# Part 2 start: 1:40PM
from pathlib import Path
import math

def get_input(test_file = False) -> list[str]:
    current_dir = Path(__file__).resolve().parent
    with open(f'{current_dir}/{"test_" if test_file else ""}input.txt', 'r', encoding="UTF-8") as f:
        return [x.strip() for x in f.readlines()]


list_ids = [int(x) for x in get_input(True)]

unique_ids = set(list_ids)

id_counts = [(x, list_ids.count(x)) for x in unique_ids]
id_counts.sort(key=lambda x: x[1], reverse=True)

top_3_ids = [x[0] for x in id_counts[:3]]
print("Part 1:", math.prod(top_3_ids)) # 11:30AM

bottom_3_ids = [x[0] for x in id_counts[-3:]]
print("Part 2:", math.prod(bottom_3_ids)) # 1:41PM
