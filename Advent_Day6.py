


def grid_move(grid):
    directions = [(-1,0), (0,1), (1,0), (0,-1)]
    d = 0
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "^":
                row,col = r,c #current

    movement = set()
    while 0 <= row < rows and 0 <= col < cols:
        movement.add((row, col))
        dr, dc = directions[d]  # vektor za dvizenje
        nr, nc = row + dr, col + dc  # expected dvizenje
        if not (0 <= nr < rows and 0 <= nc < cols):
            break

        if grid[nr][nc] == "#":
            d = (d+1) % 4 #vaka se dvizi niz 2d grid
        else:
            row,col = nr,nc
    return len(movement)


with open('/home/teodora/Downloads/advent_6.txt', 'r') as file:
    file_contents = [line.rstrip() for line in file]

print(grid_move(file_contents))


