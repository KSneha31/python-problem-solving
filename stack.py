# stack
s="ab*c**def"
stack=[]
for i in s:
    if i!='*':
        stack.append(i)
    else:
        if stack:
            stack.pop()
# x="".join(stack)
print(stack)