# 10:40AM

from pathlib import Path
import time

def get_input(test_file = False) -> list[list[str]]:
    current_dir = Path(__file__).resolve().parent
    with open(f'{current_dir}/{"test_" if test_file else ""}input.txt', 'r', encoding="UTF-8") as f:
        return [list(x.strip()) for x in f.readlines()]

map_data = get_input()

square_count = 0

for i, row in enumerate(map_data):
    for j, cell in enumerate(row):
        if cell == '#':
            # print('found # at', i, j)
            square_size = 1
            while (square_size <= len(row) - j - 1 and square_size <= len(map_data) - i - 1):
                # print('checking square size', square_size)
                if set([
                    map_data[i][j+square_size],
                    map_data[i+square_size][j],
                    map_data[i+square_size][j+square_size]
                    ]) == set(['#']):
                    # print('found square')
                    square_count += 1
                square_size += 1

print('Part 1', square_count) # 10:53AM


start = time.perf_counter()

square_count = 0
for i, row in enumerate(map_data):
    for j, cell in enumerate(row):
            # print('found # at', i, j)
        square_size = 1
        while (square_size <= len(row) - j - 1 and square_size <= len(map_data) - i - 1):
            rotation = 0
            while(rotation < square_size):
            # print('checking square size', square_size)
                if map_data[i][j+rotation] == '#':
                    the_set = set([
                        map_data[i][j+rotation],
                        map_data[i+rotation][j+square_size],
                        map_data[i+square_size-rotation][j],
                        map_data[i+square_size][j+square_size-rotation]
                        ])
                    if set([
                        map_data[i][j+rotation],
                        map_data[i+rotation][j+square_size],
                        map_data[i+square_size-rotation][j],
                        map_data[i+square_size][j+square_size-rotation]
                        ]) == set(['#']):
                        # print('found square')
                        square_count += 1
                rotation += 1
            square_size += 1
print('Part 2:', square_count) #11:08AM
print('Part 2 time:', f'{time.perf_counter() - start:.6f} seconds')
