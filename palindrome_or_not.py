height = [1,2,3,1000,9]
# left=height[0]
# right=height[0]
# max_area=0
# for i in range(len(height)):
#     if height[i]>left:
#         left=height[i]
#     for j in range(i+1,len(height)):
#         right=height[j]
#         area=min(left,right)*(j-i)
#         max_area=max(max_area,area)
# print(max_area)

left=height[0]
right=height[len(height)-1]
max_area=0