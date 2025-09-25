# tail recursion
# def nums(n):
#     if n==0:
#         return
#     print(n,end="")
#     nums(n-1)
# n=int(input())
# nums(n)

# head recursion
# def nums(n):
#     if n==0:
#         return
#     nums(n-1)
#     print(n,end="")
# n=int(input())
# nums(n)


# def nums(n):
#     if n==0:
#         return
#     print(n,end="")
#     nums(n-1)
#     if n!=1:
#         print(n,end="")
#     # nums(n-1)
# n=int(input())
# nums(n)

# factorial
# def fact(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*fact(n-1)
# n=int(input())
# print(fact(n))

# reverse an integer using recursion
# def rev_num(n,rev=0):
#     if n==0:
#         return rev
#     return rev_num(n//10,rev*10+n%10)
# num=int(input())
# print(rev_num(num))

# def is_palindrome(n,rev=0,temp=None):
#     if temp is None:
#         temp=n
#     if n==0:
#         return temp==rev
#     return is_palindrome(n//10,rev*10+n%10,temp)
# num=int(input())
# print(is_palindrome(num))

# check given input is perfect square or not
# def sqrt(n,i=0):
#     if n==i*i:
#         return True
#     if i*i>n:
#         return False
#     return sqrt(n,i+1)
# n=int(input())
# print(sqrt(n))


# check given input is power of two or not
# def p(a,b):
#     if b==0:
#         return 1
#     return a*p(a,b-1)
# a,b=map(int,input().split())
# print(p(a,b))

#reduce the number to 1
#  
def fun(n):
    if n==1:
        return 0
    elif n%2==0:
        return 1+fun(n//2)
    else:
        return 1+min(fun(n-1),fun(n+1))
n=int(input("enter the num:"))
print(fun(n))