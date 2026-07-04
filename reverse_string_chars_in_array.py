s=["h","e","l","l","o"]
n=len(s)
for i in range(n//2):
    s[i],s[n-i-1]=s[n-i-1],s[i]
    print(s[i])
    print(s[n-i-1])

print(s)