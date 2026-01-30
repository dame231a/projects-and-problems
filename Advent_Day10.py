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

def dfs1(r,c):
    if trail[r][c] == 9:
        return 1
    total=0
    for rr,cc in dirs:
        nr,nc = r + rr, c + cc
        if 0 <= nr < rows and 0 <= nc < cols:
            if trail[nr][nc] == trail[r][c] + 1:
                total+=dfs1(nr,nc)
    return total

answer = 0
for r in range(rows):
    for c in range(cols):
        if trail[r][c] == 0:
            answer += dfs1(r,c)
print(answer)