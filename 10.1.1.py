A=[]
with open ('Мощенко О.К._У-254_vvod.txt','r') as f:
    n=f.readline()
    for i in n:
        B=[int(c) for c in i.split()]
        A.append(B)
sum=0
for i in range(len(A)):
    for j in range(len(A[i])):
        sum += int(A[i][j])

k = 0
for i in range(len(A)):
    for j in range(len(A[i])):
        if int(A[i][j]) > 0: k += int(A[i][j])
with open ('Мощенко О.К._У-254_vivod.txt','w') as f:
    f.write(f'{sum} {k}')



