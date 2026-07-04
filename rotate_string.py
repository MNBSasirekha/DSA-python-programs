s="abcde"
temp=""
goal="cdeab"
for _ in range(len(s)-1,-1,-1):
    temp=s[len(s)-1]
    s=temp+s[:-1]
    print(s[:-1])
    if goal==s:
        print(True)
    
    print(s)

# for i in range(len(s)):
#     temp=s[len(s)-i-1]
#     for j in range(len(s)-2,-1,-1):
#         string+=temp+s[0:len(s)-1]
#         print(string)
#     if goal==string:
#         print(True)
#     else:
#         print(False)

