arr=list(map(int,input("Enter an array").split()))
#this is wronggggg
# for i in range(1,len(arr)):
#     for j in range(i-1,-1,-1):
#         if arr[i]<arr[j]:
#             key=arr[i] 
#             arr[i]=arr[j]
# if arr[j]<key:
#     arr[j+1]=key
# print(arr)

for i in range(1,len(arr)):
    key =arr[i]
    j=i-1
    while j>=0 and arr[j]>key:
        arr[j+1]=arr[j]
        j-=1
    arr[j+1]=key
print(arr)


