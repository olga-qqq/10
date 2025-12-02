b=[]
with open ('Мощенко О.К._У-254_vvod.txt','r') as f:
    n=f.readline()
    for k in n:
        a=[int(c) for c in k.split()]
        b.append(a)

for i in range(len(b)):
    ma=max(b[i])
    mi=min(b[i])
    i1=b[i].index(ma)
    i2=b[i].index(mi)
    b[i][0],b[i][i1]=b[i][i1],b[i][0]
    b[i][-1],b[i][i2]=b[i][i2],b[i][-1]

with open ('Мощенко О.К._У-254_vivod.txt','w') as f:
    for a in b:
        f.write(''.join(map(str,a)))
