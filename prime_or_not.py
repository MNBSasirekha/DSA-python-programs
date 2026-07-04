n=int(input("enter a number"))
count=0
arr=set()
if n==0 or n==1:
    print("0")
i=2
j=2
while i<n and j<i+1:
    if i%j==0:
        break
    i+=1
    j+=1
    arr.add(j)
print(arr)