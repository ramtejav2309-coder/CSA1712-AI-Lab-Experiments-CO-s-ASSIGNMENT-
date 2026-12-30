A = [[1, 2, 3],

 ]

B = [[9, 8, 7],

 ]

result = [[0, 0, 0],

 ]

for i in range(len(A)):
    for j in range(len(A[0])):
        result[i][j] = A[i][j] + B[i][j]

print("Sum of the two matrices:")
for row in result:
    print(row)
