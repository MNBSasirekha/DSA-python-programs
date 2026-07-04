nums=list(map(int,input("enter 0's and 1's").split()))
# count=0
# for i in range(len(nums)):
#     sub=[]
#     for j in range(i,len(nums)):
#         if nums[j]==1:
#             sub.append(nums[j])
#             if len(sub)>count:
#                 count=len(sub)
#         else:
#             break
# print(count)

count=0
max_count=0
for i in range(0,len(nums)):
    if nums[i]==1:
        count+=1
    else:
        max_count=max(count,max_count)
        count=0
    
print(max(max_count,count))