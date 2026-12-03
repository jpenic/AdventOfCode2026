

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


def get_next_coordinate_pair(x, y, delta_x, delta_y):
    return x + delta_x, y + delta_y

# idea:
# look at all positions right and down from the x,y tree found
# for each that is found, get the delta x and delta y,
# check if the delta from that one to the next one contains a tree
# check if the delta from the third one also contains a tree
def in_map_range(x, y, max_x, max_y):
    return 0 <= x < max_x and 0 <= y < max_y


def count_squares_for_position_with_rotation(map, tree_1_x, tree_1_y, max_x, max_y):
    sum_squares = 0
    for tree_2_x in range(tree_1_x, max_x):
        for tree_2_y in range(tree_1_y + 1, max_y):
            if map[tree_2_x][tree_2_y] == '.':
                continue
            delta_x = tree_2_x - tree_1_x
            delta_y = tree_2_y - tree_1_y
            tree_3_x, tree_3_y = get_next_coordinate_pair(tree_2_x, tree_2_y, delta_y, -delta_x)
            if not(in_map_range(tree_3_x, tree_3_y, max_x, max_y)):
                continue
            if map[tree_3_x][tree_3_y] == '#':
                tree_4_x, tree_4_y = get_next_coordinate_pair(tree_3_x, tree_3_y, -delta_x, -delta_y)
                if not(in_map_range(tree_4_x, tree_4_y, max_x, max_y)):
                    continue
                if map[tree_4_x][tree_4_y] == '#':
                    sum_squares += 1
    return sum_squares


def count_squares(map):
    num_rows = len(map)
    num_columns = len(map[0])
    square_count = 0

    for row_idx in range(num_rows):
        for col_idx in range(num_columns):
            if map[row_idx][col_idx] == '.':
                continue
            square_count += count_squares_for_position_with_rotation(map, row_idx, col_idx, num_rows, num_columns)

    print("Counted ", square_count, "squares.")

map = get_map('input.txt')
count_squares(map)
