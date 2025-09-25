# add two list and sort them
# l1=[1,6,8,4]
# l2=[9,7,5,10]
# l1=list(map(int,input().split()))
# l2=list(map(int,input().split()))
# add=l1+l2
# add.sort()
# print(add)

# swap of first and last elements
# l1=list(map(int,input().split()))
# l1[0],l1[-1]=l1[-1],l1[0]
# print(l1)


# print the list of elements afte removing duplicate
# l=[1,3,1,2,3,4,5,3,5,1,2]
# l1=[]
# for i in range (len(l)):
#     if i not in l1:
#         l1.append(i)
# print(l1)

# print the elemnts in the list which are repeating odd number of times
# l=list(map(int,input().split()))
# l1=[]
# for i  in range (len(l)):
#     if l.count(i)%2!=0 and i not in l1:
#         l1.append(i)
# print(l1)

#minimum of 3 numbers sum
#  l=[1,6,3,2,0,8]
# l.sort()
# print(sum(l[:3]))

# sort the even numbers in decending order and then acending order
# l=[8,5,6,9,10,5,3,11,2,1,12,4]
# l1=[]
# l2=[]
# for i in l:
#     if i%2==0:
#         l1.append(i)
#         l1.sort()
    
#     else:
#         l2.append(i)
#         l2.sort()
#         l2.reverse()
    
# print(l1)
# print(l2)
# add=l1+l2
# print(add)

# print the element in single list

l=[3,5,1,2,8,6,4,7]
l1=[]
l.sort()
for x in l:
    if x%2==0 :
        l1.insert(0,x)
    else:
        l1.append(x)
print(l1)