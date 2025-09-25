n=int(input("enter a number"))
while n>9:
    sum=0
    while n>0:
        d=n%10
        sum += d
        n//=10
    n=sum
if n==1:
    print("magic numbers")
else:
    print("not magic numbers")
