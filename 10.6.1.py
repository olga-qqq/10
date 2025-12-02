a=[]
with open ('Мощенко О.К._У-254_vvod.txt','r') as f:
    n=f.readline()
    for i in n:
        b=[int(c) for c in i.split()]
        a.append(b)

c=[]
for i in range(len(a)):
    c.append(max(a[i]))
    for j in range(len(a[i])):
        s=[]
        k=[a[i][j] for i in range(n)]
        s.append(min(k))

with open ('Мощенко О.К._У-254_vivod.txt','w') as f:
    f.write(f'{c} {s}')


