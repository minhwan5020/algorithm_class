def fibonacci(n):
    if n<0:raise ValueError('n은 0 이상입니다.')
    if n<=1:return n
    table=[0]*(n+1)
    table[1]=1
    for i in range(2,n+1):table[i]=table[i-1]+table[i-2]
    return table[n]

if __name__ == '__main__':print([fibonacci(i) for i in range(11)])
