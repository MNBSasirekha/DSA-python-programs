import math

n=int(input("enter a number"))
s=0
digit =0
temp = n 

while temp>0:
    digit = temp % 10
    s=s+math.pow(digit,3)
    temp=temp//10

if s==n:
    print("Armstrong number")
else:
    print("Not Armstrong number")