import random

def generate_maze(rows, cols, seed=None, loop_chance=0.12):
    if seed is not None:
        random.seed(seed)

    # Ensure odd dimensions
    rows = rows if rows % 2 == 1 else rows + 1
    cols = cols if cols % 2 == 1 else cols + 1

    maze = [[1 for _ in range(cols)] for _ in range(rows)]

    def carve(r, c):
        directions = [(0,2),(0,-2),(2,0),(-2,0)]
        random.shuffle(directions)

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 1 <= nr < rows-1 and 1 <= nc < cols-1:
                if maze[nr][nc] == 1:
                    maze[r + dr//2][c + dc//2] = 0
                    maze[nr][nc] = 0
                    carve(nr, nc)

    # Start carving
    maze[1][1] = 0
    carve(1, 1)

    # 🔥 ADD LOOPS (THIS IS THE KEY)
    for r in range(1, rows-1):
        for c in range(1, cols-1):
            if maze[r][c] == 1 and random.random() < loop_chance:
                if maze[r-1][c] == 0 and maze[r+1][c] == 0:
                    maze[r][c] = 0
                elif maze[r][c-1] == 0 and maze[r][c+1] == 0:
                    maze[r][c] = 0

    # Start & End
    maze[1][1] = 0
    maze[rows-2][cols-2] = 0

    return maze
