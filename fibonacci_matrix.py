def multiply(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

def matrix_power(matrix,n):
    if n==0:return [[1,0],[0,1]]
    if n==1:return [row[:] for row in matrix]
    half=matrix_power(matrix,n//2)
    result=multiply(half,half)
    return multiply(result,matrix) if n%2 else result

def fibonacci(n):
    if n<0:raise ValueError('n은 0 이상입니다.')
    if n==0:return 0
    return matrix_power([[1,1],[1,0]],n-1)[0][0]

if __name__ == '__main__':
    print([fibonacci(i) for i in range(11)])
    print(fibonacci(100))
