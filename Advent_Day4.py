import os
os.getcwd()

with open('/home/teodora/PycharmProjects/pythonProject/advent_4.txt','r') as file:
    file_contents = file.read()


directions = [(0, 1),(0, -1),(1, 0),(-1, 0),(1, 1),(1, -1),(-1, 1),(-1, -1)]

def cnt_wrd(matrix, word):
    rows,cols = len(matrix), len(matrix[0])
    l = len(word)
    counter = 0
    for r in range(rows):
        for c in range(cols):
            for dr,dc in directions:
                rr, cc = r,c
                for i in range(l):
                    if not (0 <= rr < rows and 0 <= cc < cols):
                        break
                    if matrix[rr][cc] != word[i]:
                        break
                    rr += dr
                    cc += dc
                else:
                    counter+=1

    return counter
zbor = "XMAS"
matrica = file_contents.splitlines()
print(cnt_wrd(matrica,zbor))