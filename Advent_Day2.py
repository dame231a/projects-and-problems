import os
print(os.getcwd())
"""The levels are either all increasing or all decreasing.
Any two adjacent levels differ by at least one and at most three."""
matrica = []
with open ('/home/teodora/PycharmProjects/pythonProject/advent_2.txt','r') as file: #da ne koristam absolute path, tuku relative
    for line in file:
        if line.strip():
            row = [int(x) for x in line.strip().split()]
            matrica.append(row)



def is_safe(row):
        direction = row[1] - row[0]

        if direction == 0:
            return False
        for i in range(len(row) - 1):
            diff = row[i + 1] - row[i]
            if abs(diff) > 3 or diff == 0:
                return False
            if diff * direction < 0: # da e postojano
                return False
        return True



sumaT = 0

for row in matrica:
    if is_safe(row):
        sumaT += 1

print(f'{sumaT} reports are safe')

sumaT2 = 0

for row in matrica:
    linija = row[:]
    if is_safe(row):
        sumaT2+=1
    else:
        for i in range(len(row)):
            linija = row[:i] + row[i+1:]
            if is_safe(linija):
                sumaT2 +=1
                break
            else:
                linija.append(i)

    linija.clear()

print(f'{sumaT2} reports are safe')





