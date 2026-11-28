def fibonacci(n,memo=None):
    if n<0:raise ValueError('n은 0 이상입니다.')
    if memo is None:memo=[-1]*(n+1)
    if n<=1:return n
    if memo[n]!=-1:return memo[n]
    memo[n]=fibonacci(n-1,memo)+fibonacci(n-2,memo)
    return memo[n]

if __name__ == '__main__':print(fibonacci(6))
