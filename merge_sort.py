arr1=list(map(int,input("enter first array").split()))
arr2=list(map(int,input("enter second array").split()))
def merge_array(left,right):
    result=[]
    i,j=0,0
    n,m=len(left),len(right)
    while i<n and j<m:
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    
    while i<n:
        result.append(left[i])
        i+=1
    
    while j<m:
        result.append(right[j])
        j+=1
    return result

# for i in arr1:
#     if i==j:
#         result.append(i)
#     for j in arr2:
#         if

