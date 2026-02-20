# Rotate a square matrix by 90 degress clockwise.

def rotate_matrix_90_clockwise(mat):
    n = len(mat)
    res_mat=[]
    for i in range(n):
        res_mat.append([0]*n)

    for i in range(n):
        for j in range(n):
            res_mat[j][n-i-1]=mat[i][j]

    print(res_mat)

mat = [[1,2,3],
       [4,5,6],
       [7,8,9]
       ]
mat1 = [[1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
        ]
rotate_matrix_90_clockwise(mat)


def transpose_matrix(mat):
    n = len(mat)
    mat_transpose=[]
    for i in range(n):
        mat_transpose.append([0]*n)
    
    for i in range(n-1):
        for j in range(i+1,n):
            mat[i][j],mat[j][i] = mat[j][i],mat[i][j]
    print(mat)

def reverse_row_matrix(mat):
    n = len(mat)
    for i in range(n):
        for j in range(n):
            mat[i][n-i-1],mat[i][j] = mat[i][j],mat[i][n-i-1]

    print(mat)

def rotate_matrix_90_clockwise_better(mat):
    transpose_matrix(mat)
    reverse_row_matrix(mat)
    
rotate_matrix_90_clockwise_better(mat1)


