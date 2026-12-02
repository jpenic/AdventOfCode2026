
with open('input.txt') as f:
    color_waypoints_string = f.read().split()
    color_waypoints = [x for x in color_waypoints_string[0]]
print(color_waypoints)

def create_color_distance_matrix():
    color_distance_matrix = [[0] * 6 for i in range(6)]
    for row in color_distance_matrix:
        print(row)
    print()
    for i in range(6):
        for j in range(6):
            color_distance_matrix[i][j] = j - i if j - i > 0 else 6 + (j - i)
    for row in color_distance_matrix:
        print(row)
    return color_distance_matrix

color_order = ['r', 'o', 'y', 'g', 'b', 'v']
color_order_for_sorting = ['r', 'v', 'b', 'g', 'y', 'o']

cdm = create_color_distance_matrix()

def sort_by_furthest_distance(color_waypoints):
    new_color_waypoints = []
    for color in color_order_for_sorting:
        new_color_waypoints.extend([color] * color_waypoints.count(color))
    print(new_color_waypoints)
    return new_color_waypoints

color_waypoints = sort_by_furthest_distance(color_waypoints)

distance_sum = 0
for i in range(-1, len(color_waypoints) - 1):
    if i == -1:
        current_color_idx = 0
    else:
        current_color_idx = color_order.index(color_waypoints[i])
    next_color_idx = color_order.index(color_waypoints[i+1])
    distance_sum += cdm[current_color_idx][next_color_idx]

print("Total distance travelled: ", distance_sum)