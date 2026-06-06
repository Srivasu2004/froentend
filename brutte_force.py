num=[0,1,2,0,3,0,4,0,0,5]
non_zero=[]
zero=[]
for i in num:
    if i==0:
        zero.append(i)
    else:
        non_zero.append(i)
print(non_zero,zero)
non_zero.extend(zero)
print(non_zero)
sun=[1,0,0,2,0,4,5,0,0,6]
i=0
for j in sun:
    if sun[j]==0:
        pass
    else:
        sun[j],sun[i]=sun[i],sun[j]
print(sun)