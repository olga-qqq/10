a=[]
with open ('Мощенко О.К._У-254_vvod.txt','r') as f:
    n=f.readline()
    for i in n:
        b=[int(c) for c in i.split()]
        a.append(b)

t=True
for i in range(len(a)):
    for j in range(len(a[i])):
        if a[i][j]!=a[j][i]: t=False
        break

with open ('Мощенко О.К._У-254_vivod.txt','w') as f:
    f.write(f'{t}')
