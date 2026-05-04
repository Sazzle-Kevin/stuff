### Maze Runner ###


def abstand(n):
    print("\n" * (n - 1))


def maze_runner(maze):
    goal = False
    map = maze[0].copy()
    abstand(20)
    for i in range(len(map)):
        if 2 in map[i]:
            y = i
            x = map[y].index(2)

        print(map[i])

    while True:
        d = input(
            """
        YOU (2) have to get to the GOAL (3)   -   Avoid traps and walls (1)
        W = Up  -  D = Right  -  S = Down  -  A = Left
        
                            """
        )
        if d == "w":
            map[y][x] = 0
            y -= 1
            map[y][x] += 2
            # time.sleep(0.5)
        elif d == "d":
            map[y][x] = 0
            x += 1
            map[y][x] += 2
            # time.sleep(0.5)
        elif d == "s":
            map[y][x] = 0
            y += 1
            map[y][x] += 2
            # time.sleep(0.5)
        elif d == "a":
            map[y][x] = 0
            x -= 1
            map[y][x] += 2
            # time.sleep(0.5)
        if d:
            abstand(20)
        for j in range(len(map)):
            print(map[j])

        if y < 0 or y > len(map) or x < 0 or x > len(map[y]):
            abstand(20)
            print(" You died.".center(60, " "))
            abstand(4)
            return "dead"
        elif map[y][x] == 3:
            abstand(20)
            print(" You died.".center(60, " "))
            abstand(4)
            return "dead"
        elif map[y][x] == 5:
            goal = True

        if goal == True:
            try:
                maze_runner(maze[1:])
            except IndexError:
                abstand(2)
                print(
                    "YOU DID IT!!!\n".center(60, " "),
                    "You became the MAZE RUNNER!".center(60, " "),
                )
                abstand(2)
                break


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

maze_runner(mazes)
# maze_runner(maze2)
# maze_runner(maze3)
# maze_runner(maze4)
