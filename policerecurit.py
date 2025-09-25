l=[1,-1,1,-1,-1,1,1,1]
police=0
unsolved=0
for i in l:
    if i==-1:
        if police>0:
            police -= 1
        else:
            unsolved += 1
    else:
        police += i
print(unsolved)