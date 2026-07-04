arr=list(map(int,input().split()))
k=int(input())
for i in range(k):
    temp=arr[len(arr)-1]
    for j in range(len(arr)-2,-1,-1): #time complexity= O(n*k)
        arr[j+1]=arr[j]
    arr[0]=temp
print(arr)

#another method using list operations with time complexity = O(n)
arr=list(map(int,input().split()))
k=int(input())
n=len(arr)
rotations= k % n
for i in range(rotations):
    e=arr.pop()
    arr.insert(0,e)

#another method using list slicing
arr=list(map(int,input().split()))
k=int(input())
n=len(arr)
for i in range(n):
    arr[:]=arr[n-k:]+arr[:n-k]

