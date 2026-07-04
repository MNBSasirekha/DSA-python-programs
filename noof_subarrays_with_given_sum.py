arr=list(map(int,input().split()))
k=12450
count=0
for i in range(len(arr)):
    s=0
    for j in range(i,len(arr)):
        s+=arr[i]
        print(s)
        print()
        if s==k:
            count+=1
print(count)
