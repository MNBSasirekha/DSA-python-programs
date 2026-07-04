def solve(arr,target,index=0,total=0,result=None,current=None):
    if result is None:
        result=[]
    if current is None:
        current=[]

    if total==target:
        result.append(current[:])
        return
    if total>target :
        return
    if index>=len(arr):
        return
    
    current.append(arr[index])
    solve(arr,target,index,total+arr[index],result,current)

    current.pop()
    solve(arr,target,index+1,total,result,current)

    return result
arr=[2,3,6,7]
print(solve(arr,7))