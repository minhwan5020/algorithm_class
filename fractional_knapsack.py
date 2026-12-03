def fractional_knapsack(items,capacity):
    if capacity<0:
        return None
    for weight,value in items:
        if weight<=0:
            return None
    total=0.0;selected=[]
    for index,(weight,value) in sorted(enumerate(items),key=lambda item:item[1][1]/item[1][0],reverse=True):
        if capacity<=0:break
        if value<=0:continue
        fraction=min(1,capacity/weight)
        total+=value*fraction;capacity-=weight*fraction
        selected.append((index+1,fraction))
    return total,selected

if __name__ == '__main__':print(fractional_knapsack([(3,15),(5,20),(3,9),(4,14)],10))
