n=int(input())
sum=0
while n!=0:
    digit=n%10
    sum=sum+digit
    n=n//10
print(sum)
for i in range(2,sum):
    if sum%i==0:
        print("a googly number")
        break
else:
    print("not a googly number")