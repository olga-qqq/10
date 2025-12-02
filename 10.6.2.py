a=[]
with open ('Мощенко О.К._У-254_vvod.txt','r') as f:
    n=f.readline()
    for i in n:
        b=[int(c) for c in i.split()]
        a.append(b)

k=a[0][0]
i1=0
j1=0
for i in range(n):
    if a[i][i]>k:
        k=a[i][i]
        i1=i
        j1=i
    if a[i][n-1-i]>k:
        k=a[i][n-1-i]
        i1=i
        j1=n-1-i
c=n//2
a[i1][j1],a[c][c]=a[c][c],a[i1][j1]

with open ('Мощенко О.К._У-254_vivod.txt','w') as f:
    for b in a:
        f.write(''.join(map(str,a)))