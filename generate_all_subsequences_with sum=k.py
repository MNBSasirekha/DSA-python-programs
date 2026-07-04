def solve(nums,target,index=0,total=0,subset=None,result=None ):
    if total==target:
        result.append(subset.copy())
        return
    elif total>target:
        return
    if index>=len(nums):
        return 
    subset.append(nums[index])
    sum=total+nums[index]
    solve(index+1,sum,subset)
    e=subset.pop()
    sum=sum-e
    solve(index+1,sum,subset)

    return result

print(solve())