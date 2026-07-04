arr=list(map(int,input("Enter an list").split()))
max_ele=0
sec_max=0
for i in range(len(arr)):
    if arr[max_ele]<arr[i]:
        sec_max=max_ele
        max_ele=i
    elif arr[sec_max]<arr[i]<arr[max_ele]:
        sec_max=i
print(arr[sec_max])
