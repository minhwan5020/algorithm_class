def greedy_change(amount,coins=(500,100,50,10)):
    if amount<0:
        return None
    for coin in coins:
        if coin<=0:
            return None
    result={}
    for coin in sorted(set(coins),reverse=True):
        count,amount=divmod(amount,coin)
        if count:result[coin]=count
    return result,amount

if __name__ == '__main__':
    print(greedy_change(800))
    print(greedy_change(6,[1,3,4]))
