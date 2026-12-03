

def get_map(path):
    with open(path) as f:
        lines = f.readlines()

    map = []
    for line in lines:
        row = [x for x in line if x in ['#', '.']]
        map.append(row)
    for m in map:
        print(m)

    return map

map = get_map('input.txt')

def get_max_square_size(i, j, rows, cols):
    return min(rows - i - 1, cols - j - 1)

def count_squares_for_position(map, x, y, size):
    print(x, y, size)
    if map[x][y + size] == "#" \
        and map[x + size][y] == '#' \
        and map[x + size][y + size] == '#':
        return 1
    else:
        return 0

def count_squares(map):
    num_rows = len(map)
    num_columns = len(map[0])
    square_count = 0

    for row_idx in range(num_rows):
        for col_idx in range(num_columns):
            if map[row_idx][col_idx] == '.':
                continue
            max_square_size = get_max_square_size(row_idx, col_idx, num_rows, num_columns)

            for i in range(1, max_square_size + 1):
                square_count += count_squares_for_position(map, row_idx, col_idx, i)

    print("Counted ", square_count, "squares.")

count_squares(map)