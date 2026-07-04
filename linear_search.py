arr=list(map(int,input("Enter a list").split()))
n=int(input("Enter the element to find"))
for i in range(len(arr)):
    if arr[i]==n:
        print("Element found at index:", i)
        break