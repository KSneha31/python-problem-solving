# bubble sort
# arr=[3,7,6,5,9,1,2,4]
# n=len(arr)
# for i in range(n):
#     for j in range(0,n-i-1):
#         if arr[j]>arr[j+1]:
#             arr[j],arr[j+1]=arr[j+1],arr[j]
# print(arr)

# selection sort
# arr=[4,1,2,5,6,3]
# n=len(arr)
# for i in range(n):
#     min=i
#     for j in range(i+1,n):
#         if arr[j]<arr[min]:
#             min=j
#     arr[i],arr[min]=arr[min],arr[i]
# print(arr)

# insertion sort
# arr=[5,2,9,1]
# n=len(arr)
# for i in range(1,n):
#     key=arr[i]
#     j=i-1
#     while j>=0 and arr[j]>key:
#         arr[j+1]=arr[j]
#         j -=1
#     arr[j+1]=key
# print(arr)

# quick sort
# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     pivot = arr[0]
#     left = [x for x in arr[1:] if x <= pivot]
#     right =[x for x in arr[1:] if x > pivot]
#     return quick_sort(left) + [pivot] + quick_sort(right)
# arr = [6, 7, 3, 4, 1, 2]
# print(quick_sort(arr))

# merge sort
# def merge_sort(arr):
#     if len(arr)<=1:
#         return arr
#     mid=len(arr)//2
#     left=merge_sort(arr[:mid])
#     right=merge_sort(arr[mid:])
#     return merge(left,right)
# def merge(left,right):
#     result=[]
#     i=j=0
#     while i<len(left) and j<len(right):
#         if left[i]<right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])
#             j+=1
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result
# arr=[5,2,9,1,6,3]
# print(merge_sort(arr))

# linked list
# class SLL:
#     def insert_at_end(self, data):
#         print()
#         new1 = Node(data)
#         if self.head is None:
#             self.head = new1
#         else:
#             temp = self.head
#             while temp.next != None:
#                 temp = temp.next
#             temp.next=new1

# sum of all nodes

            