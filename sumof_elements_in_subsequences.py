def backtrack(arr,index=0,current=None,result=None):
    if current is None:
        current=[]
    if result is None:
        result=[]
    if index>=len(arr):
        result.append(sum(current))
        return
    
  
    current.append(arr[index])
    backtrack(arr,index+1,current,result)

    current.pop()
    backtrack(arr,index+1,current,result)

    return result

nums=[1,2,3]
print(backtrack(nums))


    