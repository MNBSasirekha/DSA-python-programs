#decimal->binary
# n=int(input("enter a number:"))
# binary=""
# while n>0:
#     if n%2==1:
#         binary+="1"
#     else:
#         binary+="0"
#     n=n//2
# binary=binary[::-1]
# print(binary)


#binary->decimal
# n=str(input("enter a binary number"))
# decimal=0
# for i in range(len(n)):
#     if n[len(n)-i-1]=="1":
#         decimal=decimal+pow(2,i)
#     else:
#         decimal+=0
    
# print(decimal)

#swapping of two numbers
a=5
b=10
a=a^b
b=a^b
a=a^b
print(a,b)

#check if the ith bit is set or not

n=1101
i=2
if (n&(1<<i))!=0:
    print(True)
else:
    print(False)






# s="1000"
# print()
# for i in range(len(s)):
#     print(i)
# print()
# for i in range(len(s)):
#     print(s[i])
# print()
# for i in range(len(s)-1,-1,-1):
#     print(i)
# print()
# for i in range(len(s)-1,-1,-1):
#     print(s[i])  
# print()
# for i in range(len(s)-1,-1,-1):
#     print(i)
# print()
# for i in range(len(s)):
#     print(s[len(s)-i-1])


