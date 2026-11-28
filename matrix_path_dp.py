def matrix_path(matrix):
    if not matrix or not matrix[0]:raise ValueError('빈 행렬입니다.')
    rows,cols=len(matrix),len(matrix[0])
    if any(len(row)!=cols for row in matrix):raise ValueError('행 길이가 다릅니다.')
    costs=[[0]*cols for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            if i==j==0:costs[i][j]=matrix[i][j]
            elif i==0:costs[i][j]=matrix[i][j]+costs[i][j-1]
            elif j==0:costs[i][j]=matrix[i][j]+costs[i-1][j]
            else:costs[i][j]=matrix[i][j]+min(costs[i-1][j],costs[i][j-1])
    return costs[-1][-1],costs

if __name__ == '__main__':
    matrix=[[6,7,12,5],[5,3,11,18],[7,17,3,3],[8,10,14,9]]
    answer,table=matrix_path(matrix)
    print(answer)
    for row in table:print(row)
