def knapsack(items,capacity):
    if capacity<0 or any(w<=0 for w,v in items):raise ValueError('유효하지 않은 용량 또는 무게입니다.')
    table=[[0]*(capacity+1) for _ in range(len(items)+1)]
    for i,(weight,value) in enumerate(items,1):
        for limit in range(capacity+1):
            table[i][limit]=table[i-1][limit]
            if weight<=limit:table[i][limit]=max(table[i][limit],table[i-1][limit-weight]+value)
    selected=[];limit=capacity
    for i in range(len(items),0,-1):
        if table[i][limit]!=table[i-1][limit]:
            selected.append(i);limit-=items[i-1][0]
    return table[-1][-1],list(reversed(selected))

if __name__ == '__main__':print(knapsack([(2,3),(3,4),(4,5),(5,6)],5))
