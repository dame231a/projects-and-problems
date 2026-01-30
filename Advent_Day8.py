with open('/home/teodora/Downloads/advent8.txt', 'r') as file:
    grid = file.read().splitlines()

rows = len(grid)
cols = len(grid[0])

antennas = {}
for r in range(rows):
    for c in range(cols):
        ch = grid[r][c]
        if ch != ".":
            antennas.setdefault(ch, []).append((r, c))

nodes = set()
for positions in antennas.values():
    for p in positions:
        nodes.add(p)
    n = len(positions)
    for i in range(n):
        for j in range(i + 1, n):
            r1, c1 = positions[i]
            r2, c2 = positions[j]
            dr = r2 - r1
            dc = c2 - c1
            k = 1
            while True:
                rr = r1 - k * dr
                cc = c1 - k * dc
                if 0 <= rr < rows and 0 <= cc < cols:
                    nodes.add((rr, cc))
                    k += 1
                else:
                    break
            k = 1
            while True:
                rr = r2 + k * dr
                cc = c2 + k * dc
                if 0 <= rr < rows and 0 <= cc < cols:
                    nodes.add((rr, cc))
                    k += 1
                else:
                    break

print(len(nodes))
