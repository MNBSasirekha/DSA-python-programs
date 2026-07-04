arr=list(map(int,input("Enter an array").split()))
n=int(input("enter the target"))
count=0
for i in range(len(arr)):
    if arr[i]==n:
        count+=1
print(count)
