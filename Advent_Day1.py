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

suma1=0
proizvod = 0
for i in range(len(levo)):
    for j in range(len(desno)):
        if levo[i] == desno[j]:
            suma1+=1
    proizvod += (levo[i]*suma1)
    suma1 = 0

print(proizvod)




