arr=[-2,5,-1]
lower=-2
upper=2
count=0
subsets=[]
sum_arr=[]
for i in range(len(arr)):
    for j in range(i+1,len(arr)+1):
        subsets.append(arr[i:j])

for i in subsets:
    s=sum(i)
    sum_arr.append(s)

for i in sum_arr:
    if lower<=i<=upper:
        count+=1

