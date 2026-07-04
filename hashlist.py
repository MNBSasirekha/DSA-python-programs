# n=list(map(int,input("enter numbers btw 1 and 10").split()))
# m=list(map(int,input("enter any numbers").split()))
# hash_list=[0]*11

# for i in n:
#     hash_list[i]+=1

# for i in m:
#     if i in n:
#         print(hash_list[i])
#     else:
#         print(0)

# n=list(map(str,input("enter alphabets btw a and z").split()))
# m=list(map(str,input("enter any alphabets").split()))
# hash_list=[0]*26

# for i in n:
#     ascii=ord(i)  #here ord(i) gives the standard ascii code for a given alphabet
#     index=ascii-97
#     hash_list[index]+=1

# for i in m:
#     if i in n:
#         ascii=ord(i)
#         index=ascii-97
#         print(hash_list[index])
#     else:
#         print(0)

# a=ord("!")
# print(a)

n=[5,6,7,7,1,9,111,1,1,5,1,1]
dict={}
for i in range(len(n)):
    if n[i] in dict:
        dict[n[i]]+=1
    else:
        dict[n[i]]=1
print(dict)

