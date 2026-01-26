import os
os.getcwd()

with open('/home/teodora/Downloads/advent_5.txt','r') as file:
    f_rules, f_update = file.read().strip().split("\n\n")

rules = [tuple(map(int, f.split("|"))) for f in f_rules.splitlines()]


def rule_check(rules, update):
    pos = {page: i for i, page in enumerate(update)}
    for a,b in rules:
        if a in pos and b in pos:
            if pos[a] > pos[b]:
                return False
    return True

def invalid_rep(rules, update):

        graph = {x: [] for x in update}
        indeg = {x: 0 for x in update}

        for a, b in rules:
            if a in graph and b in graph:
                graph[a].append(b)
                indeg[b] += 1
        queue = [x for x in update if indeg[x] == 0]
        result = []

        while queue:
            x = queue.pop(0)
            result.append(x)
            for y in graph[x]:
                indeg[y] -= 1
                if indeg[y] == 0:
                    queue.append(y)
        return result

suma1 = 0
suma2 = 0

for line in f_update.splitlines():
    update = list(map(int,line.split(",")))
    if rule_check(rules,update):
        suma1 += update[len(update) // 2]

    else:
        popravka = invalid_rep(rules,update)
        suma2 += popravka[len(popravka) // 2]



print(f'Sumata na srednite vrednosti e {suma1}')
print(f'Rezultat od vtor del na zadacata e {suma2}')

