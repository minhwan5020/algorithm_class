def matrix_chain(dimensions):
    n=len(dimensions)-1
    if n<=0:return 0,''
    costs=[[0]*n for _ in range(n)]
    split=[[None]*n for _ in range(n)]
    for length in range(2,n+1):
        for i in range(n-length+1):
            j=i+length-1;costs[i][j]=float('inf')
            for k in range(i,j):
                value=costs[i][k]+costs[k+1][j]+dimensions[i]*dimensions[k+1]*dimensions[j+1]
                if value<costs[i][j]:costs[i][j],split[i][j]=value,k
    def parentheses(i,j):
        if i==j:return f'A{i+1}'
        k=split[i][j]
        return '('+parentheses(i,k)+' '+parentheses(k+1,j)+')'
    return costs[0][-1],parentheses(0,n-1)

if __name__ == '__main__':print(matrix_chain([4,5,9,8,10,100,5]))
