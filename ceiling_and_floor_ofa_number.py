arr=list(map(int,input("Enter an array").split()))
target=int(input("Enter the target"))
floor=-1
ceiling=-1
for i in range(len(arr)):
    if target==arr[i]:
        floor=i
        ceiling=i
    elif i+1<len(arr) and arr[i]<target and target<arr[i+1]:
        floor=i
        ceiling=i+1
print(f"[{arr[floor]},{arr[ceiling]}]")
