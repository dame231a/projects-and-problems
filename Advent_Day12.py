
with open("/home/teodora/Downloads/advent12.txt") as f:
    grid = [list(line.strip()) for line in f]

rows = len(grid)
cols = len(grid[0])

visited = set()

dirs = [(1,0), (-1,0), (0,1), (0,-1)]

def dfs(sr, sc):
    stack = [(sr, sc)]
    visited.add((sr, sc))
    letter = grid[sr][sc]

    area = 0
    perimeter = 0

    while stack:
        r, c = stack.pop()
        area += 1

        for dr, dc in dirs:
            nr, nc = r + dr, c + dc

            if not (0 <= nr < rows and 0 <= nc < cols):
                perimeter += 1
            elif grid[nr][nc] != letter:
                perimeter += 1
            elif (nr, nc) not in visited:
                visited.add((nr, nc))
                stack.append((nr, nc))

    return area, perimeter


total = 0

for r in range(rows):
    for c in range(cols):
        if (r, c) not in visited:
            area, perimeter = dfs(r, c)
            total += area * perimeter

print(total)

