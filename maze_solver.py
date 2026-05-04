### Maze Solver ###

first_maze = [
    "xxxxxxxxxxx",
    "xx      xxx",
    "x xx xxxxxx",
    "x xx xxx xx",
    "         xx",
    "xxxxxxx xxx",
    "xxxxxxx xxx",
    "xx        x",
]

start = {"x": 7, "y": 1}
end = {"x": 9, "y": 7}
wall = "x"


def maze_solver(maze, start, end, wall, visited=None):

    if start == end:
        return [end]

    x, y = start["x"], start["y"]

    if visited == None:
        visited = []

    if x < 0 or y < 0 or y >= len(maze) or x >= len(maze[y]) or maze[y][x] == wall:
        return None

    visited.append(start)

    directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]

    for i in directions:
        new_start = {"x": x + i[0], "y": y + i[1]}

        if new_start in visited:
            continue
        else:
            route = maze_solver(maze, new_start, end, wall, visited)

        if route:
            return [start] + route


print("\n", maze_solver(first_maze, start, end, wall), "\n")
