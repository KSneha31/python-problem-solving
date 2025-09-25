weight=int(input())
if (weight%2==0 and weight>2):
    x=weight//2
    if x%2==0:
        print(x,x)
    else:
        print(x-1,x+1)
else:
    print("no")
   