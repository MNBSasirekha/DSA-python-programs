def binarySearch(arr,low,high):
    if low>high:
        return -1
    mid=(low+high)//2
    if arr[mid]==target:
        