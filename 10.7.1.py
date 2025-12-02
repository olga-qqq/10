a=[]
with open ('Мощенко О.К._У-254_vvod.txt','r') as f:
    n=f.readline()
    for i in n:
        b=[int(c) for c in i.split()]
        a.append(b)

c=[[0]*n for _ in range(len(a))]
k=0
for i in range(len(a)):
    for j in range(len(a[i])):
        c[i][j]=a[k]
        c[j][i]=a[k]
        k+=1

with open ('Мощенко О.К._У-254_vivod.txt','w') as f:
    for b in a:
        f.write(''.join(map(str,a)))