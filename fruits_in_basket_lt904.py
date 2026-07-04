fruits = [0,1,2,2]
count=0
sub=dict()
for i in fruits:
    sub[i]=sub.get(i,0)+1
print(sub)
values=sorted(sub.values(),reverse=True)
print(values[0]+values[1])