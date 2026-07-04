#for array of numbers
# nums = [1,12,-5,-6,50,3]
# k = 4
# i=0
# j=k
# max_avg=0
# while i<=j and j<len(nums)+1:
#     s=sum(nums[i:j])/k
#     max_avg=max(max_avg,s)
#     i+=1
#     j+=1  
# print(max_avg)


#for string
s = "abciiidef"
k = 3
i=0
j=k
max_count=0
while i<=j and j<=len(s):
    sub=s[i:j]
    count=0
    for l in sub:
        if l in "aeiou":
            count+=1
            max_count=max(count,max_count)
    i+=1
    j+=1
print(max_count)
