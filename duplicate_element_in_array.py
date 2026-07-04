arr=[3,2,1,3,4]
my_dict=dict()
for i in range(len(arr)):
    my_dict[arr[i]]=my_dict.get(arr[i],0)+1
    if my_dict[arr[i]]>1:
        print(arr[i])
    # if arr[i] in my_dict:
    #     my_dict[arr[i]]+=1
    #     print(my_dict[arr[i]])
print(my_dict)



# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#         if arr[i]==arr[j]:
#             print(arr[i])
