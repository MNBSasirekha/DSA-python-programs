def backtrack(k,n,index=0,total=0,current=None,result=None):
    if result is None:
        result=[]
    if current is None:
        current=[]
    if total==k:
        result.append(current[:])
        return
    if index>=len(nums):
        return
    
    nums=[1,2,3,4,5,6,7,8,9]
    
