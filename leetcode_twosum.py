# n= int(input("Enter a number"))
# factor=0
# for i in range(1,n+1):
#     if(n%i==0):
#         print(i)
#         factor+=1
# print("No of factors:",factor)   
from math import sqrt
num=int(input("enter a number"))
result=[]
for i in range(1,int(sqrt(num)+1)):
    if num%i==0:
        result.append(i)
    elif(num//i!=i):
        result.append(num//i)
print(result)
 
