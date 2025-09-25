
# def sqr(n):
#     return n*n
# n=int(input())
# res=sqr(n)
# print(res)

# 
# s=lambda n:n*n
# n=int(input())
# res=s(n)
# print(res)

# 
# f=lambda a,b:a+b
# n=int(input())
# m=int(input())
# result=f(n,m)
# print(result)

# filter with function
# def even(n):
#     return n%2==0
# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(even,nums))
# print(evens)

# filter without function
# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(lambda n:n%2==0,nums))
# print(evens)

# maps
# def update(n):
#     return n*2
# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(lambda n:n%2==0,nums))
# doubles=list(map(update,evens))
# print(doubles)

# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(lambda n:n%2==0,nums))
# doubles=list(map(lambda n:n*2,evens))
# print(doubles)

# reduce without functions
# from functools import reduce
# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(lambda n:n%2==0,nums))
# doubles=list(map(lambda n:n*2,evens))
# num=reduce(lambda a,b:a+b,doubles)
# print(doubles)
# print(num)