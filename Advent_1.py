import os
print(os.getcwd())

left = []
right = []
suma = 0

with open('/home/teodora/Downloads/advent1.txt' , 'r') as file:
    for line in file:
        a,b = line.split()
        left.append(int(a))
        right.append(int(b))



levo = sorted(left, reverse=True)
desno = sorted(right, reverse=True)
for i in range(len(levo)):
    suma += abs(levo[i] - desno[i])
print(suma)







