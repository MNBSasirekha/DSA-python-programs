s="aa"
t="a"
dict1={}
dict2={}
for i in range(len(s)):
    dict1[s[i]]=1
    if s[i] in dict1:
        dict1[s[i]]+=1
for i in range(len(t)):
    dict2[t[i]]=1
    print(dict2)
    if t[i] in dict2:
        dict2[t[i]]+=1
print(dict1,dict2)
if dict1==dict2:
    print(True)
else:
    print(False)
# str1=sorted(s)
# str2=sorted(t)
# n=max(len(s),len(t))
# for i in range(n):
#     if len(s)==len(t) and str1==str2:
#         print(True)
#     else:
#         print(False)

