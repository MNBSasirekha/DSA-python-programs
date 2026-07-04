def backtrack(nums,target,index=0,result=None,subset=None):
    if subset is None:
        subset=[]
    if result is None:
        result=[]
    
    if target==0:
        result.append(subset.copy())
        return
    if target<0:
        return
    if index>=len(nums):
        return
    
    for i in range(index,len(nums)):
        if i>index and nums[i]==nums[i-1]:
            continue
        subset.append(nums[i])
        backtrack(nums,target-nums[i],i+1,result,subset)
        subset.pop()
    return result

nums= [10,1,2,7,6,1,5]
n=8
nums.sort()
print(backtrack(nums,n))