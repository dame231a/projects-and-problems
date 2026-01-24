import os
os.getcwd()
#mul(X,Y)
with open('/home/teodora/PycharmProjects/pythonProject/advent_3.txt', 'r') as file:
    file_content = file.read()

txt = file_content

i = 0
suma = 0
enabled = True
while i < len(txt):
    if txt.startswith("don't", i):
        enabled = False
        i += 5
    if txt.startswith("do", i):
        enabled = True
        i += 2

    if txt.startswith("mul(", i):
        end = txt.find(")", i)
        if end != -1:
            inside = txt[i+4:end]
            if inside.count(",") == 1 and all(c.isdigit() or c=="," for c in inside) and enabled:
                x1, y1 = inside.split(",")
                x, y = int(x1), int(y1)
                suma += x * y
                i = end + 1
                continue
    i += 1

print(suma)



