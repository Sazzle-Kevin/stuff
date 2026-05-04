### Maze Runner ###

level = 0


def abstand(n):
    print("\n" * (n - 1))


def position(maze):
    for i in range(len(maze)):
        if 2 in maze[i]:
            y = i
            x = maze[y].index(2)
            return x, y


def print_maze(maze):
    abstand(20)
    print(f"Level {level}".center((len(maze[0]) * 3), " "))
    abstand(1)
    for j in range(len(maze)):
        print(maze[j])


def level_up():
    global level
    level += 1


def maze_runner(maze: list):
    if not maze:
        return None

    level_up()
    map = maze[0]
    print_maze(map)
    x, y = position(map)

    while True:
        d = input(
            """
        YOU (2) have to reach the GOAL (3)   -   Avoid traps and walls (1)
                W = Up  -  D = Right  -  S = Down  -  A = Left
        
                            """
        )
        if d.lower() == "w":
            map[y][x] = 0
            y -= 1
            map[y][x] += 2
        elif d.lower() == "d":
            map[y][x] = 0
            x += 1
            map[y][x] += 2
        elif d.lower() == "s":
            map[y][x] = 0
            y += 1
            map[y][x] += 2
        elif d.lower() == "a":
            map[y][x] = 0
            x -= 1
            map[y][x] += 2
        if d:
            print_maze(map)

        if y < 0 or y > len(map) or x < 0 or x > len(map[y]) or map[y][x] == 3:
            abstand(20)
            print("You died.".center(60, " "))
            abstand(8)
            return
        elif map[y][x] == 5:
            if len(maze) <= 1:
                abstand(20)
                print(
                    " 🎉 YOU DID IT!!! 🎉".center(60, " "),
                    "\n",
                    "You became the MAZE RUNNER!".center(60, " "),
                )
                abstand(8)
                return
            break
    maze_runner(maze[1:])


maze1 = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 3],
    [1, 0, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 2, 1, 1, 1, 1, 1],
]
maze2 = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 3],
    [1, 0, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 1],
    [1, 0, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 2, 1, 1, 1, 1, 1],
]
maze3 = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 0, 3],
    [2, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 0, 1],
    [1, 1, 0, 1, 1, 1, 1, 1],
    [1, 1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1],
]
maze4 = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 1, 1, 1],
    [1, 0, 1, 1, 1, 0, 0, 3],
    [1, 0, 1, 0, 0, 0, 1, 1],
    [1, 0, 0, 0, 1, 1, 0, 2],
    [1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1],
]
maze5 = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1],
    [1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1],
    [1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1],
    [1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 3],
    [1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1],
    [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]
mazes = [maze1, maze2, maze3, maze4, maze5]
test_mazes = [maze1, maze2]
maze_runner(mazes)
