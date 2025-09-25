# print wheather num is even or odd without using %
# n=int(input("enter a number:"))
# if n&1==0:
#     print("even number")
# else:
#     print("odd nummber")

# swaping of two numbers without using temp variable
# a,b=map(int,input().split())
# a=a+b
# b=a-b
# a=a-b
# print(a,b)
# a=a^b
# b=a^b
# a=a^b
# print(a,b)

# find xor of 1 to 10
# n=int(input())
# if n%4==1:
#     print(1)
# elif n%4==2:
#     print(n+1)
# elif n%4==0:
#     print(n)
# else:
#     print(0)

# find out xor from given range
# def XoR(n):
#     if n%4==1:
#          return 1
#     if n%4==2:
#         return n+1
#     if n%4==3:
#         return 0
#     if n%4==0:
#         return n
# n=int(input("enter n:"))
# print(XoR(n))

# def XoR(n):
#     if n%4==1:
#          return 1
#     if n%4==2:
#         return n+1
#     if n%4==3:
#         return 0
#     if n%4==0:
#         return n
# l,r=map(int,input("enter n:").split())
# a=XoR(r)
# b=XoR(l-1)
# print(a^b)