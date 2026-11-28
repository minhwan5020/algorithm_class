def greedy_change(amount,coins=(500,100,50,10)):
    if amount<0 or any(c<=0 for c in coins):raise ValueError('금액은 음수가 아니고 동전은 양수여야 합니다.')
    result={}
    for coin in sorted(set(coins),reverse=True):
        count,amount=divmod(amount,coin)
        if count:result[coin]=count
    return result,amount

if __name__ == '__main__':
    print(greedy_change(800))
    print(greedy_change(6,[1,3,4]))
