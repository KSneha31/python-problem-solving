# dynamic input of string
# s=input()
# ca=0
# cd=0
# for char in s:
#     if char.isalpha():
#         ca += 1
#     if char.isdigit():
#         cd += 1
# print(ca,cd)

# s=input()
# c=0
# a=0
# v='aeiouAEIOU'
# for char in s:
#     if char in v:
#         c += 1
#     if char not  in v:
#         a+= 1
# print(c,a)   

#finding length
# s=input()
# print(len(s))

# string space replacing with replace keyword
# s=input()
# s=s.replace(" ","-")
# print(s)

# string space replacing without replace keyword
# s=input("enter string")
# s1=" "
# for char in s:
#     if char.isspace():
#         s1 += '-'
#     else:
#         s1 += char
# print(s1)

# with using title
# s=input()          
# s1=s.title()
# print(s1)

# without using title
# s=input()
# words=s.split()
# res=''
# for word in words:
#     cap=word[0].upper()+word[1:]
#     res=res+' '+cap
# print(res)

# reverse a string without using slicing
# s=input()
# s1=''
# for i in range(len(s)-1,-1,-1):
#     s1+=s[i]
# print(s1)

# length of longest word in a sentence and print word
# s=input()
# l=s.split()
# length=0
# lword=''
# for word in l:
#     if len(word)>length:
#         length=len(word)
#         lword=word
# print(length)
# print(lword)

# palindrome
# s=input()
# if s==s[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")

# remove duplicate in a string
# s=input()
# s1=''
# for word in s:
#     if word not in s1:
#         s1+=word
# print(s1)
      
# most frequent character
s=input("enter string:")
freq={}
for char in s:
    if char not in freq:
        freq[char]=1
    else:freq[char]+=1
m=max(freq.values())
for i in freq:
    if freq[i]==m:
        print(i)
