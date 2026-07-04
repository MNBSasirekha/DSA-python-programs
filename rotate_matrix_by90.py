rows,cols=map(int,input("Enter rows and columns of the matrix").split())
matrix=[]
for i in range(rows):
    row=list(map(int,input().split()))
    matrix.append(row)

def rotateRows(matrix):
    rows=len(matrix)
    cols=len(matrix[0])
    for i in range(rows):
        matrix[i].reverse()

for i in range(rows):
    for j in range(i+1,cols):
        matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]

rotateRows(matrix)

for i in range(rows):
    for j in range(cols):
        print(matrix[i][j],end=" ")
    print()