with open('/home/teodora/Downloads/advent10.txt','r') as file:
    trail = [list(map(int,line.strip())) for line in file]

rows = len(trail)
cols = len(trail[0])

dirs = [(1,0), (-1,0), (0,1), (0,-1)]

def dfs(r,c,found):
    if trail[r][c] == 9:
        found.add((r,c))
        return
    for rr,cc in dirs:
        nr,nc = r + rr, c + cc
        if 0 <= nr < rows and 0 <= nc < cols:
            if trail[nr][nc] == trail[r][c] + 1:
                dfs(nr,nc,found)


total = 0
for r in range(rows):
    for c in range(cols):
        if trail[r][c] == 0:
            found = set()
            dfs(r,c,found)
            total+=len(found)
print(total)

"""
d = 0
z = 1 # za sledniot clen
for r in range(rows):
    for c in range(cols):
        if trail[r][c] == 1:
            row,col = r,c
            counter.append(trail[r][c])
            dr, dc = dirs[d]  # vektor za dvizenje
            nr, nc = row + dr, col + dc  # expected dvizenje
            while z < 8:
                if trail[nr][nc] == trail[r][c] + z:
                    d = (d+1) % 4
                    z+=1
                else:
                    continue
            """