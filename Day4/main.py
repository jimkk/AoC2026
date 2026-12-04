from pathlib import Path

def get_input(test_file = False) -> list[str]:
    current_dir = Path(__file__).resolve().parent
    with open(f'{current_dir}/{"test_" if test_file else ""}input.txt', 'r', encoding="UTF-8") as f:
        return [x.strip() for x in f.readlines()]

def solve_barcode(barcode: str) -> int:
    for seq_length in range(1, len(barcode)+1):
        barcode_parts = [
            len(set(barcode[x::seq_length].replace('?', '')))
                for x in range(seq_length)]
        if max(barcode_parts) <= 1:
            return seq_length
    return -1

barcodes = get_input()

barcode_instructions = []

for barcode in barcodes:
    barcode_instructions += [solve_barcode(barcode)]

print('Part 1', sum(barcode_instructions))

print('Part 2', solve_barcode(''.join([x for y in barcodes for x in y])))
