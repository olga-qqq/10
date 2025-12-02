a=[]
with open ('Мощенко О.К._У-254_vvod.txt','r') as f:
    n=f.readline()
    for i in n:
        b=[int(c) for c in i.split()]
        a.append(b)


s=sum(a[0])
t=True
for i in range(len(a)):
    if sum(a[i])!=s: t=False
    break
for j in range(len(a)):
    c=0
    for i in range(len(a)):
        c+=a[i][j]
    if c!=s: t=False
    break

with open ('Мощенко О.К._У-254_vivod.txt','w') as f:
    f.write(f'{sum} {c}')
