def min_coins(amount,coins=(2,5)):
    if amount<0:
        return None
    for coin in coins:
        if coin<=0:
            return None
    costs=[float('inf')]*(amount+1);costs[0]=0
    for value in range(1,amount+1):
        for coin in coins:
            if coin<=value:costs[value]=min(costs[value],costs[value-coin]+1)
    return -1 if costs[amount]==float('inf') else costs[amount]

if __name__ == '__main__':
    print([min_coins(i) for i in range(11)])
    print(min_coins(6,[1,3,4]))
