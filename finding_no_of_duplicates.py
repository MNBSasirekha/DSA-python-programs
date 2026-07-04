arr=list(map(int,input("Enter an array").split()))
arr1=[]
for i in range(len(arr)):
    if arr[i] not in arr1:
        arr1.append(arr[i])
n=len(arr)-len(arr1)
print(n)