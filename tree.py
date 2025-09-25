# class node:
#     def __init__(self,root):
#         self.data=root
#         self.left=None
#         self.right=None

# def inorder(root):
#     if(root==None):
#         return
#     inorder(root.left)
#     print(root.data,end=" ")
#     inorder(root.right)

# def preorder(root):
#     if(root==None):
#         return
#     print(root.data,end=" ")
#     preorder(root.left)
#     preorder(root.right)

# def postorder(root):
#     if(root==None):
#         return
#     postorder(root.left)
#     postorder(root.right)
#     print(root.data,end=" ")

# root=node(10)
# root.left=node(5)
# root.right=node(20)
# root.left.left=node(2)
# root.left.right=node(8)
# root.right.left=node(15)
# root.right.right=node(25)
# root.left.left.left=node(1)
# print(inorder(root))
# print(preorder(root))
# print(postorder(root))

# level order
# def levelorder(root):
#     q=[]
#     q.append(root)
#     while (len(q))!=0:
#         root=q.pop(0)
#         print(root.data,end="")
#         if root.left is not None:
#             q.append(root.left)
#         if root.right is not None:
#             q.append(root.right)
#     print((levelorder(root)))

# # # #level order
# def levelorder(root):
#     if root is None:
#         return
#     q = []
#     q.append(root)
#     while len(q) != 0:
#         node = q.pop(0)  
#         print(node.data, end=" ")
#         if node.left is not None:
#             q.append(node.left)
#         if node.right is not None:
#             q.append(node.right)
# levelorder(root)


# #sum of even nodes
# def postorder(root):
#     if root==None:
#         return 
#     postorder(root.left)
#     postorder(root.right)
#     print(root.data,end=" ")
# def sum_of_nodes(root):
#     if root is None:
#         return 0
#     return root.data + sum_of_nodes(root.left)+sum_of_nodes(root.right)
# def sum_of_even_nodes(root):
#     if root is None:
#         return 0
#     current=root.data if root.data %2==0 else 0
#     return current + sum_of_even_nodes(root.left) + sum_of_even_nodes(root.right)
# sum_of_even_nodes(root)

# height 
# def height(root):
#     if root is None:
#         return -1
#     return max(height(root.left),height(root.right))+1
# def level

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.level = 0 
def topview(root):
    print()
    q=[]
    d=dict()
    root.level=0
    q.append(root)
    while len(q)!=0:
        root=q.pop(0)
        if root.level not in d:
            d[root.level]=root.data
        if root.left is not None:
            q.append(root.left)
            root.left.level=root.level-1
        if root.right is not None:
            q.append(root.right)
            root.right.level=root.level+1
    for i in sorted(d):
        print(d[i],end=" ")

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.right = Node(4)
root.right.left = Node(5)
root.right.right = Node(6)

topview(root)