# s=str(input("enter a roman number"))
# I=1
# V=5
# X=10
# L=50
# C=100
# D=500
# M=1000
# i=0
# while i>=0:        
#     if s[i]<s[i+1]:
#         s = int(s[i]) - int(s[i+1])
#     else:
#         s= int(s[i]) + int(s[i+1])
# print(s)

n=int(input("enter a number"))
temp =n
reverse = 0
while n>0:
    rem = temp % 10
    reverse = (reverse * 10) + rem
    temp = temp // 10
print(reverse)

