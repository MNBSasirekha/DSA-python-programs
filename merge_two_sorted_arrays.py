arr1=list(map(int,input("Enter list1").split()))
arr2=list(map(int,input("Enter list2").split()))

new_arr=arr1+arr2
result=[]

for i in range(len(new_arr)):
    if new_arr[i] not in result:
        result.append(new_arr[i])

print(result)