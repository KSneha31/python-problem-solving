n=int(input())
sqr=n*n
sum=0
while sqr>0:
    d=sqr%10
    sum=sum+d
    sqr=sqr//10
if n==sum:
    print("neon number")
else:
    print("not neon number")

