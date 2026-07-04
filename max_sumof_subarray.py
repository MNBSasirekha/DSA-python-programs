arr = list(map(int, input("Enter an array").split()))
max_profit = 0
min_price = float("-inf")
for i in range(0, len(arr)):
    min_price = min(min_price, arr[i])
    max_profit = max(max_profit, arr[i] - min_price)
print(max_profit)


# total=0
# max_sum=float("-inf")
# for i in range(len(arr)):
#     total=0
#     for j in range(i,len(arr)):
#         total+=arr[j]
#         max_sum=max(max_sum,total)
# print(max_sum)