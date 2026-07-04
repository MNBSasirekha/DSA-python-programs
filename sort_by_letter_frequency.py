s="Aabb"
result=""
my_dict={}
for i in s:
    my_dict[i]=my_dict.get(i,0)+1
sorted_char=sorted(my_dict.items(),key=lambda x:x[1],reverse=True)
print(sorted_char)
for ch,freq in sorted_char:
    result+=(ch*freq)
print(result)