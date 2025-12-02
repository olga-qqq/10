a=[]
with open ('Мощенко О.К._У-254_vvod.txt','r') as f:
    n=f.readline()
    for i in n:
        b=[int(c) for c in i.split()]
        a.append(b)

su=[sum(b) for b in a]
i1=su.index(min(su))
i2=su.index(max(su))

with open ('Мощенко О.К._У-254_vivod.txt','w') as f:
    f.write(f'{a[i1]} {a[i2]}')


