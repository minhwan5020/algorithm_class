def knapsack(items,capacity):
    if capacity<0:
        return None
    for weight,value in items:
        if weight<=0:
            return None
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
