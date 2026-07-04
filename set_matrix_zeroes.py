def markInfinity(arr,rows,cols):    
    rows=len(arr)
    cols=len(arr[0])
    for i in range(rows):
        if arr[i][cols-1]!=0:
            arr[i][cols-1]=float("-inf")
    for j in range(cols):
        if arr[rows-1][j]!=0:
            arr[rows-1][j]=float("-inf")
def setZeroes(self,arr)->None:
    for i in range(rows):
        for j in range(cols):
            if arr[i][j]==0:
                self.markInfinity(arr,i,j)
    for i in range(rows):
        for j in range(cols):
            if arr[i][j]==float("-inf"):
                arr[i][j]=0
               
rows,cols=map(int,input("Enter rows and cols").split())
arr=[]
for i in range(rows):
    row=list(map(int,input(f"Enter {cols} elements for row {i+1}:").split()))
    arr.append(row)
markInfinity(arr,rows,cols)
print(arr)
#time complexity of the above solution is more than O(n^2)



