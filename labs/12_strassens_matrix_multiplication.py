# Strassen's Matrix Multiplication
# Matrices must be square and have the same order.
def add(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]

def subtract(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]

def standard_multiply(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n))
             for j in range(n)] for i in range(n)]

def strassen(A, B):
    n = len(A)
    if n <= 2 or n % 2 != 0:
        return standard_multiply(A, B)

    k = n // 2
    A11 = [row[:k] for row in A[:k]]
    A12 = [row[k:] for row in A[:k]]
    A21 = [row[:k] for row in A[k:]]
    A22 = [row[k:] for row in A[k:]]
    B11 = [row[:k] for row in B[:k]]
    B12 = [row[k:] for row in B[:k]]
    B21 = [row[:k] for row in B[k:]]
    B22 = [row[k:] for row in B[k:]]

    M1 = strassen(add(A11, A22), add(B11, B22))
    M2 = strassen(add(A21, A22), B11)
    M3 = strassen(A11, subtract(B12, B22))
    M4 = strassen(A22, subtract(B21, B11))
    M5 = strassen(add(A11, A12), B22)
    M6 = strassen(subtract(A21, A11), add(B11, B12))
    M7 = strassen(subtract(A12, A22), add(B21, B22))

    C11 = add(subtract(add(M1, M4), M5), M7)
    C12 = add(M3, M5)
    C21 = add(M2, M4)
    C22 = add(add(subtract(M1, M2), M3), M6)

    result = []
    for i in range(k):
        result.append(C11[i] + C12[i])
    for i in range(k):
        result.append(C21[i] + C22[i])
    return result

n = int(input("Enter matrix order (power of 2 recommended): "))
print("Enter matrix A row by row:")
A = [list(map(int, input().split())) for _ in range(n)]
print("Enter matrix B row by row:")
B = [list(map(int, input().split())) for _ in range(n)]

if any(len(row) != n for row in A + B):
    print("Error: each matrix must be square.")
else:
    print("Product matrix:")
    for row in strassen(A, B):
        print(*row)
