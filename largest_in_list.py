# arr=list(map(int,input("Enter an array").split()))
# max=0
# for i in range(len(arr)):
#     if arr[max]<arr[i]:
#         max=i
# print(arr[max])

#reverse an array
# arr=list(map(int,input("Enter an array").split()))
# n=len(arr)
# for i in range(n//2):
#     arr[i],arr[n-i-1]=arr[n-i-1],arr[i]
# print(arr)

#sorted list or not
arr=list(map(int,input("Enter an array").split()))
for i in range(len(arr)):
    if arr[i]>arr[i+1]:
        print("Not Sorted")
    else:
        print("Sorted")
        
