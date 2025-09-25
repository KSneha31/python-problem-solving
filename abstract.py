# from abc import ABC,abstractmethod
# class vechile(ABC):
#     def __init__(self,n):
#         self.no_of_tyres=n
#     def start(self):
#         pass 
#     def manfac(self):
#         pass
#     def display(self):
#         print("hi i am calling from vechile class")

# linear search1
# arr = [1, 2, 3, 4, 5, 6]
# key=int(input("Enter the key:"))
# for i in range(0,len(arr)):
#     if arr[i] == key:
#         print("element is found at index", i)
#         break
# else:
#     print("element is not found")


# def search(list1,key):
#     for i in range(len(list1)):
#         if key == list1[i]:
#             print("key is found at index", i)
#             break
#     else:
#         print("key not found")
# list1 = [1, 2, 3, 4, 5, 6, 7, 8]
# key = int(input("Enter the key:"))
# search(list1,key)

# binary search
# arr = [1, 2, 5, 7, 8, 3, 4]
# key =7
# low = 0
# high = len(arr)-1
# res=-1
# while low <= high:
#     mid = (low + high) // 2
#     if arr[mid] == key:
#         print("Key is found at index", mid)
#         break
#     elif key > arr[mid]:
#         low = mid + 1
#     else:
#         high = mid - 1

# first and last occurence
# def binary_search(list1, n, target):
#     low = 0
#     high = n - 1
#     result = -1
#     while low <= high:
#         mid = (low + high) // 2
#         if target == list1[mid]:
#             result = mid
#             high = mid - 1
#         elif target < list1[mid]:
#             high = mid - 1
#         else:
#             low = mid + 1
#     return result
# list1 = [1, 2, 2, 4, 4, 5]
# target = 4
# n = len(list1) - 1
# print(binary_search(list1,n,target))

# finding the minimum element
# arr=[2,3,4,1,2,3]
# low,high=0,len(arr)-1
# while low<high:
#     mid=(low+high)//2
#     if arr[mid]>arr[high]:
#         low=mid+1
#     else:
#         high=mid
# print(arr[low])

# peak element
arr = [2, 1, 3, 4, 5, 6]
low, high = 0, len(arr)-1
while low < high:
    mid = (low + high) // 2
    if arr[mid] < arr[mid + 1]:
        low = mid + 1
    else:
        high = mid
print(low)