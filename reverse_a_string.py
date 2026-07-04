# s=str(input("Enter a string:"))
# rev=""
# for i in s:
#     rev=i+rev
#     print(rev)
num=str(input("Enter a number:"))
num[::-1]
nums=""
new=""
for i in num:
    if int(i)%2==0:
        new=s[:]
    nums=i+nums
print(nums)