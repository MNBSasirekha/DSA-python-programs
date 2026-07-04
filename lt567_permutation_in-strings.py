s1 = "ab"
s2 = "eidbaooo"
n=len(s1)
flag=0
my_dict=dict()
for i in s1:
    my_dict[i]=my_dict.get(i,0)+1
print(my_dict)
for i in range(len(s2)):
    window=s2[i:i+n]
    print(window)
    my_dict2=dict()
    for j in window:
        my_dict2[j]=my_dict2.get(j,0)+1 
        print(my_dict2)
        if my_dict==my_dict2:
            flag=1
if flag:
    print(True)
else:
    print(False)
            