a=[[1,2,3],[4,5,6],[7,8,9]]
print(a)
#number of rows
print(len(a))
#number of column
print(len(a[0]))
for i in range(0,len(a)):
    for j in range(0,len(a[0])):
        print(a[i][j],end="    ")
    print("\n")

rows=int(input("Enter the number of rows "))
column=int(input("Enter the number of columns "))
matrix=[]
for i in range(rows):
    temp=[]
    for j in range(column):
        b=int(input("Enter your element "))
        temp.append(b)
    matrix.append(temp)
for i in range(0,rows):
    for j in range(0,column):
        print(matrix[i][j],end="    ")
    print("\n")

matrixa=[[1,2],[3,4]]
matrixb=[[5,6],[7,8]]
add=[[0,0],[0,0]]
sub=[[0,0],[0,0]]
for i in range (2):
    for j in range (2):
        add[i][j]=matrixa[i][j]+matrixb[i][j]
        sub[i][j]=matrixa[i][j]-matrixb[i][j]
for i in range(0,2):
    for j in range(0,2):
        print(add[i][j],end="    ")
    print("\n")
for i in range(0,2):
    for j in range(0,2):
        print(sub[i][j],end="    ")
    print("\n")

result = [[0,0], [0,0]]
for i in range(0,2):
  for j in range(0,2):
    for k in range(0,2):
      result[i][j] = result[i][j] + (matrixa[i][k] * matrixb[k][j]) 
      
for i in range(2):
    for j in range(2):
        print(result[i][j], end = " ")
    print("\n")