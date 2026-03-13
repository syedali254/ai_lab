

def display_matrix(matrix, label):
    print(f"\n{label}:")
    for row in matrix:
        
        for val in row:
            print(f"{val:<5}", end=" ")
        print()

def add_matrices(A, B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return "Error: Dimensions mismatch"
    result = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        result.append(row)
    return result

def multiply_matrices(A, B):
    if len(A[0]) != len(B):
        return "Error: Multiplication not possible"
    result = []
    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            sum_val = 0
            for k in range(len(B)):
                sum_val += A[i][k] * B[k][j]
            row.append(sum_val)
        result.append(row)
    return result

def transpose(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]

def determinant(M):
    if len(M) == 2:
        return M[0][0]*M[1][1] - M[0][1]*M[1][0]
    if len(M) == 3:
        # laplace expnsion
        a, b, c = M[0]
        d, e, f = M[1]
        g, h, i = M[2]
        return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)
    return "Determinant only for 2x2 or 3x3"


# test matrices
m1 = [[1, 2], [3, 4]]
m2 = [[5, 6], [7, 8]]

display_matrix(m1, "Matrix A")
display_matrix(m2, "Matrix B")

res_add = add_matrices(m1, m2)
display_matrix(res_add, "A + B")

res_mult = multiply_matrices(m1, m2)
display_matrix(res_mult, "A * B")

res_transpose=transpose(m1)
display_matrix(res_transpose,"Transpose of matrix A")

res_detr=determinant(m2)
print("\nDeterminant of matrix B:", res_detr)