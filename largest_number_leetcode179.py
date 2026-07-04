nums=[3,30,34,5,9]
temp=[]
for i in range(len(nums)):
    while nums[i]>0:
        digit=nums[i]%10
        nums[i]=nums[i]//10
        temp.append(digit)
list=temp.sort()
print(list)
result=""
for i in range(len(temp)-1,-1,-1):
    result+=str(temp[i])
print(result)
