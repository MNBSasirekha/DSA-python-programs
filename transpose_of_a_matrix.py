nums=[[5,9,1],[2,3,7]]
transpose=[[0]*len(nums) for _ in range(len(nums[0]))]
for i in range(len(nums)):
    for j in range(len(nums[0])):
        transpose[j][i]=transpose[i][j]