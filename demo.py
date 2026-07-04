#to find max substring and max length of substring with no duplicates in a string

# s=str(input("enter string s"))
# max_len=0
# max_sub=""
# for i in range(len(s)):
#     sub=""
#     for j in range(i,len(s)):
#         if s[j] not in sub:
#             sub+=s[j]
#             if len(sub)>max_len:
#                 max_len=len(sub)
#                 max_sub=sub
#         else:
#             break

# print(max_sub)
# print(max_len)

#to find max length of palindrome in a string
# s=str(input("Enter a string:"))
# rev=""
# n=len(s)
# for i in range(n-1,-1,-1):
#     rev+=s[i]
# if rev==s:
#     print("Palindrome")
# else:
#     print("Not")

s = "abc"
subsets = []

for i in range(2**len(s)):
    temp = ""

    for j in range(len(s)):
        if i & (1 << j):
            temp += s[j]

    subsets.append(temp)

print(subsets)


s="egg"
t="add"
my_dict={}
result=""
for i in range(len(s)):
    if s[i] not in my_dict:
        my_dict[s[i]]=t[i]
    result+=my_dict[s[i]]
if result==t:
    print(True)
else:
    print(False)
print(result)