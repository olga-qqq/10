a=[]
with open ('Мощенко О.К._У-254_vvod.txt','r') as f:
    n=f.readline()
    for i in n:
        b=[int(c) for c in i.split()]
        a.append(b)

for i in range(len(a)):
    for j in range(len(a[i])):
        if a[i][j]>0: a[i][j]=1
        if a[i][j]<0: a[i][j]=0

with open ('Мощенко О.К._У-254_vivod.txt','w') as f:
    for b in a:
        f.write(''.join(map(str,a)))