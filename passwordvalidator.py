p=input()
lc,uc,lwc,dc,sp,cc=1,1,1,1,1,0
sp_count=0
fc=0
c=0
l=len(p)
if not l>6 and l<22:
    c=1
for i in range(l):
    if p[i].isupper():
        up = 0
    if p[i].islower():
        lc=0
    if p[i].isdigit():
        dc=0
    if sp_count>=2:
        sp=0
    if i+1<l and p[i]==p[i+1]:
        cc =0
fc+=uc+lc+dc+sp+cc+c
print(fc)

