#subsequence: a continuous or non-continuous sequence which follows a specific order

def subseq(arr,index,current=None,result=None):
    if current is None:
        current=[]
    if result is None:
        result=[]
    if index==len(arr):
        result.append(current[:])
        return result
    
    current.append(arr[index])
    subseq(arr,index+1,current,result)

    current.pop()
    subseq(arr,index+1,current,result)

    return result

nums=[5,9,7]
print(subseq(nums, 0))
