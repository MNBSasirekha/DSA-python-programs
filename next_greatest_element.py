nums1 = [4,1,2]
nums2 = [1,3,4,2]
my_dict=dict()
stack=[]
for i in range(len(nums2)):
    for j in range(i+1,len(nums2)):
        stack.append(nums2[i])
        
    