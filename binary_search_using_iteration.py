arr=list(map(int,input("Enter a list").split()))
target=int(input("Enter the integer to search"))
low=0
high=len(arr)-1
found=False
while low<=high:
    mid=(low+high)//2
    if target<arr[mid]:
        high=mid-1
    elif target>arr[mid]:
        low=mid+1
    else:
        found=True
        print(f"Element found at{mid} position")
        break
if low>high:
    print("Element not found")
if found:
    print(f"Element found at position{mid}")
    
